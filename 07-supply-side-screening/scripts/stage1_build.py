#!/usr/bin/env python3
"""
Stage 1 Unified Local Parser & Multi-Channel Candidate Pool Builder
Reads all raw primary-source files in 07-supply-side-screening/raw/ plus
existing repo master files, normalizes person entities without false merges,
and emits:
  - data/stage1_works.json     (all parsed works/awards with raw provenance)
  - data/stage1_pool.json      (deduplicated person-centric Stage 1 pool)
  - data/stage1_pool.csv       (flat spreadsheet-ready Stage 1 pool)
  - data/stage1_summary.json   (channel counts, overlap matrix, birth-year coverage)
"""

import csv
import glob
import html
import json
import os
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
REPO_DIR = "/Users/daniel/workspace/satoshi"
RAW_DIR = os.path.join(BASE_DIR, "raw")
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

TOPIC_KEYWORDS = [
    "timestamp", "time-stamp", "time stamp", "notar", "hash chain", "merkle",
    "ecash", "e-cash", "electronic cash", "digital cash", "digital currency",
    "electronic money", "e-money", "micropayment", "micro-payment", "payment",
    "double-spend", "double spend", "blind signature", "anonymous cash",
    "proof of work", "proof-of-work", "hashcash", "client puzzle", "cpu cost",
    "peer-to-peer", "peer to peer", "p2p", "distributed hash", "dht",
    "byzantine", "consensus", "quorum", "sybil", "reputation", "trust",
    "elliptic curve", "ecdsa", "secp", "discrete log",
    "mixnet", "mix-net", "onion routing", "anonym", "remailer", "unlinkab",
    "game theor", "mechanism design", "incentive", "auction", "econom",
    "random walk", "gambler", "ruin", "poisson", "martingale", "markov",
]
TOPIC_RE = re.compile("|".join(re.escape(k) for k in TOPIC_KEYWORDS), re.I)

MONETARY_KEYWORDS = [
    "cash", "money", "currency", "payment", "micropayment", "micro-payment",
    "double-spend", "double spend", "mint", "coin", "bank", "clearing",
    "monetary", "auction", "pricing", "market", "econom", "incentive",
    "mechanism design", "billing", "credit", "ledger", "escrow",
]
MONETARY_RE = re.compile("|".join(re.escape(k) for k in MONETARY_KEYWORDS), re.I)

PROB_KEYWORDS = [
    "probab", "stochastic", "random walk", "poisson", "markov", "martingale",
    "gambler", "ruin", "queue", "branching", "percolation", "concentration",
    "asymptotic", "bayesian", "monte carlo", "brownian", "limit theorem",
]
PROB_RE = re.compile("|".join(re.escape(k) for k in PROB_KEYWORDS), re.I)

CRYPTO_KEYWORDS = [
    "crypt", "signature", "hash", "timestamp", "time-stamp", "merkle",
    "elliptic", "ecdsa", "rsa", "cipher", "zero-knowledge", "zero knowledge",
    "commitment", "secret sharing", "protocol", "authenticat", "blind",
    "pseudonym", "anonym", "mixnet", "mix-net", "onion", "byzantine",
    "sybil", "proof-of-work", "proof of work", "puzzle", "pki", "certificate",
]
CRYPTO_RE = re.compile("|".join(re.escape(k) for k in CRYPTO_KEYWORDS), re.I)

SYSTEMS_P2P_KEYWORDS = [
    "peer-to-peer", "peer to peer", "p2p", "distributed", "network",
    "protocol", "routing", "overlay", "dht", "chord", "kademlia", "pastry",
    "gnutella", "bittorrent", "file sharing", "replicated", "storage",
    "fault toleran", "consensus", "byzantine", "operating system", "kernel",
    "c++", "windows", "socket", "tcp",
]
SYSTEMS_P2P_RE = re.compile("|".join(re.escape(k) for k in SYSTEMS_P2P_KEYWORDS), re.I)


def strip_diacritics(s: str) -> str:
    nfd = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


def clean_html_text(s: str) -> str:
    s = html.unescape(s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def extract_birth_year_from_author(raw: str):
    """Extract Library of Congress style birth year like '1976-' or '1972-2014'."""
    m = re.search(r",\s*(19\d{2})\s*[-–](?:\s*(?:19|20)\d{2})?\s*$", raw.strip())
    if m:
        yr = int(m.group(1))
        if 1920 <= yr <= 1995:
            return yr
    return None


def parse_person_name(raw_name: str):
    """
    Returns (display_name, canonical_key, birth_year_or_None) or (None, None, None) if invalid.
    Conservative canonical_key:
      - If first token has >=2 letters: 'first_lower last_lower'
      - If first token is 1-letter initial: 'f. last_lower' (prevents false merges!)
    """
    if not raw_name:
        return None, None, None
    s = html.unescape(raw_name).strip()
    s = re.sub(r"\[omid:[^\]]+\]", "", s)
    s = re.sub(r"\([^)]*\)", "", s)
    birth_year = extract_birth_year_from_author(s)
    s = re.sub(r"\s+", " ", s).strip(" ,;.*•-|")
    if not s or len(s) < 3:
        return None, None, None
    # Remove trailing life dates like ', 1976-' or ', 1972-2010' or ', 1974-.'
    s = re.sub(r",\s*(?:ca\.\s*)?19\d{2}\s*[-–]?(?:\s*(?:19|20)\d{2})?\.?\s*$", "", s).strip()
    # Remove trailing degree/suffix clutter
    s = re.sub(r"\b(Ph\.?D\.?|M\.?S\.?|Jr\.?|Sr\.?|III|II|IV)\b\.?", "", s, flags=re.I).strip(" ,;")
    s = re.sub(r"^(Dr\.?|Prof\.?|Mr\.?|Ms\.?)\s+", "", s, flags=re.I).strip()

    # Reject obvious non-person strings
    low_s = s.lower()
    bad_phrases = [
        "anonymous", "et al", "unknown", "committee", "session", "panel",
        "keynote", "break", "lunch", "dinner", "registration", "reception",
        "university", "institute", "laboratory", "department", "corporation",
        "microsoft", "google", "ibm", "proceedings", "workshop", "symposium",
        "tutorial", "opening", "closing", "welcome", "invited talk", "chair",
        "sponsors", "program", "schedule", "banquet", "coffee", "business meeting",
        "rump session", "tba", "tbd", "none", "all authors", "various",
    ]
    if any(bp in low_s for bp in bad_phrases):
        return None, None, None
    if re.search(r"\d", s) or "@" in s or "http" in low_s:
        return None, None, None

    # Convert "Last, First Middle" -> "First Middle Last"
    if "," in s:
        parts = [p.strip() for p in s.split(",") if p.strip()]
        if len(parts) == 2 and parts[0] and parts[1]:
            s = f"{parts[1]} {parts[0]}"
        else:
            s = " ".join(parts)

    s = re.sub(r"\s+", " ", s).strip()
    # Fix ALL-CAPS (e.g. Putnam 1994)
    if s.isupper():
        s = " ".join(
            tok if (len(tok) <= 2 and "." in tok) else tok.capitalize()
            for tok in s.split()
        )

    tokens = [t for t in s.split() if t]
    if len(tokens) < 2 or len(tokens) > 6:
        return None, None, None

    # Strip punctuation from tokens for key
    clean_tokens = [re.sub(r"[^a-zA-Z\-']", "", strip_diacritics(t)).lower() for t in tokens]
    clean_tokens = [t for t in clean_tokens if t]
    if len(clean_tokens) < 2:
        return None, None, None

    first = clean_tokens[0]
    # Handle multi-part surname prefixes like van, von, de, da, di, del, la, le, st
    surname_prefixes = {"van", "von", "de", "da", "di", "del", "della", "la", "le", "du", "des", "st", "ben", "al", "el"}
    if len(clean_tokens) >= 3 and clean_tokens[-2] in surname_prefixes:
        last = f"{clean_tokens[-2]} {clean_tokens[-1]}"
    else:
        last = clean_tokens[-1]

    if len(last) < 2:
        return None, None, None

    if len(first) == 1:
        # Check if second token is actually a full given name (like "J. Michael Smith")
        if len(clean_tokens) >= 3 and len(clean_tokens[1]) >= 2 and clean_tokens[1] not in surname_prefixes:
            key = f"{first}. {clean_tokens[1]} {last}"
        else:
            key = f"{first}. {last}"
    else:
        key = f"{first} {last}"

    return s, key, birth_year


def split_author_list(s: str):
    """Split an author string like 'Alice Smith, Bob Jones, and Carol Lee'."""
    s = html.unescape(s).strip()
    s = re.sub(r"\s+", " ", s)
    # Remove bracketed affiliations like (MIT)
    s = re.sub(r"\([^)]*\)", "", s)
    # Replace ' and ' / ' & ' with comma
    s = re.sub(r"\s+and\s+|\s*&\s*", ", ", s, flags=re.I)
    parts = [p.strip() for p in re.split(r"[,;]", s) if p.strip()]
    return parts


def parse_year(val):
    if val is None:
        return None
    m = re.search(r"\b(19[6-9]\d|200[0-8])\b", str(val))
    return int(m.group(1)) if m else None


# =====================================================================
# PARSERS PER CHANNEL
# =====================================================================

def parse_channel1_citations():
    """OpenCitations COCI + Meta + Semantic Scholar (Haber 1991, Bayer 1993, Haber 1997, Merkle 1980)."""
    seed_files = {
        "haber1991": "coci_haber1991.json",
        "bayer1993": "coci_bayer1993.json",
        "haber1997": "coci_haber1997.json",
        "merkle1980": "coci_merkle1980.json",
    }
    doi_to_seeds = defaultdict(set)
    doi_to_coci_year = {}
    for seed, fn in seed_files.items():
        path = os.path.join(RAW_DIR, fn)
        if not os.path.exists(path):
            continue
        rows = json.load(open(path))
        for r in rows:
            yr = parse_year(r.get("creation"))
            if yr and yr <= 2008:
                citing = (r.get("citing") or "").strip().lower()
                if citing:
                    doi_to_seeds[citing].add(seed)
                    if citing not in doi_to_coci_year:
                        doi_to_coci_year[citing] = yr

    works = []
    seen_dois = set()
    seen_titles = set()

    for p in sorted(glob.glob(os.path.join(RAW_DIR, "ocmeta_batch_*.json"))):
        rows = json.load(open(p))
        for r in rows:
            ids = r.get("id") or ""
            m_doi = re.search(r"doi:([^\s]+)", ids, re.I)
            doi = m_doi.group(1).strip().lower() if m_doi else ""
            yr = parse_year(r.get("pub_date")) or doi_to_coci_year.get(doi)
            if yr and yr > 2008:
                continue
            title = (r.get("title") or "").strip()
            venue = re.sub(r"\[[^\]]+\]", "", r.get("venue") or "").strip()
            raw_authors = [a.strip() for a in (r.get("author") or "").split(";") if a.strip()]
            seeds = sorted(doi_to_seeds.get(doi, set()))
            if doi:
                seen_dois.add(doi)
            norm_t = re.sub(r"\W+", "", title.lower())
            if norm_t:
                seen_titles.add(norm_t)
            works.append({
                "channel": "CH1_CITATION",
                "subsource": "opencitations_meta",
                "work_id": f"doi:{doi}" if doi else f"oc:{os.path.basename(p)}:{title[:30]}",
                "year": yr,
                "title": title,
                "venue": venue,
                "seeds": seeds,
                "authors_raw": raw_authors,
                "raw_file": os.path.basename(p),
            })

    # Add Semantic Scholar Haber 1991 citations (pre-2009) not already covered by OpenCitations
    s2_path = os.path.join(RAW_DIR, "s2_cites_haber1991_o0.json")
    if os.path.exists(s2_path):
        s2 = json.load(open(s2_path))
        for item in s2.get("data", []):
            cp = item.get("citingPaper") or {}
            yr = cp.get("year")
            if not yr or int(yr) > 2008:
                continue
            ext = cp.get("externalIds") or {}
            doi = (ext.get("DOI") or "").strip().lower()
            title = (cp.get("title") or "").strip()
            norm_t = re.sub(r"\W+", "", title.lower())
            if (doi and doi in seen_dois) or (norm_t and norm_t in seen_titles):
                continue
            if doi:
                seen_dois.add(doi)
            if norm_t:
                seen_titles.add(norm_t)
            authors_raw = [a.get("name", "") for a in (cp.get("authors") or []) if a.get("name")]
            works.append({
                "channel": "CH1_CITATION",
                "subsource": "semantic_scholar_haber1991",
                "work_id": f"s2:{cp.get('paperId', '')}",
                "year": int(yr),
                "title": title,
                "venue": cp.get("venue") or "",
                "seeds": ["haber1991"],
                "authors_raw": authors_raw,
                "raw_file": "s2_cites_haber1991_o0.json",
            })

    return works


def parse_channel2_eprint():
    """Parse all 27 IACR ePrint 1996-2008 HTML pages."""
    works = []
    seen_ids = set()
    block_re = re.compile(
        r'href="/((?:199[6-9]|200[0-8])/\d+)"[^>]*>\1</a>.*?'
        r'<div class="papertitle">(.*?)</div>.*?'
        r'<div class="summaryauthors">(.*?)</div>',
        re.S | re.I,
    )
    cat_re = re.compile(r'<small class="badge category[^"]*">(.*?)</small>', re.S | re.I)

    for p in sorted(glob.glob(os.path.join(RAW_DIR, "eprint_*.html"))):
        txt = open(p, errors="ignore").read()
        for m in block_re.finditer(txt):
            eid = m.group(1).strip()
            if eid in seen_ids:
                continue
            seen_ids.add(eid)
            yr = int(eid.split("/")[0])
            title = clean_html_text(m.group(2))
            auth_str = clean_html_text(m.group(3))
            cat_m = cat_re.search(m.group(0))
            cat = clean_html_text(cat_m.group(1)) if cat_m else ""
            authors_raw = split_author_list(auth_str)
            works.append({
                "channel": "CH2_EPRINT",
                "subsource": f"iacr_eprint_{yr}",
                "work_id": f"eprint:{eid}",
                "year": yr,
                "title": title,
                "venue": f"IACR ePrint ({cat})" if cat else "IACR ePrint",
                "category": cat,
                "topic_match": bool(TOPIC_RE.search(title)),
                "authors_raw": authors_raw,
                "raw_file": os.path.basename(p),
            })
    return works


def parse_channel2_venues():
    """Parse official FC/PET pages (where paper lists exist) + security/privacy papers from cr_venue_pet.json."""
    works = []
    seen_keys = set()

    # 1) official_pet2007.html: <li><a href="...">Title</a><br><i>Authors (Affil)</i></li>
    p2007 = os.path.join(RAW_DIR, "official_pet2007.html")
    if os.path.exists(p2007):
        txt = open(p2007, errors="ignore").read()
        for m in re.finditer(r"<li>\s*<a[^>]*>(.*?)</a>\s*<br\s*/?>\s*<i>(.*?)</i>", txt, re.S | re.I):
            title = clean_html_text(m.group(1))
            auth_raw = clean_html_text(m.group(2))
            authors = split_author_list(auth_raw)
            if title and authors:
                works.append({
                    "channel": "CH2_VENUE",
                    "subsource": "official_pet2007",
                    "work_id": f"pet2007:{title[:40]}",
                    "year": 2007,
                    "title": title,
                    "venue": "PET 2007 (Privacy Enhancing Technologies)",
                    "authors_raw": authors,
                    "raw_file": "official_pet2007.html",
                })

    # 2) official_pet2008.html: <td><b>Title</b><br><i>Authors</i></td> or similar
    p2008 = os.path.join(RAW_DIR, "official_pet2008.html")
    if os.path.exists(p2008):
        txt = open(p2008, errors="ignore").read()
        for m in re.finditer(r"<td[^>]*>(.*?)<br\s*/?>\s*<i>(.*?)</i>\s*</td>", txt, re.S | re.I):
            title = clean_html_text(m.group(1))
            auth_raw = clean_html_text(m.group(2))
            if any(x in title.lower() for x in ["reception", "lunch", "break", "registration", "banquet", "opening", "session"]):
                continue
            authors = split_author_list(auth_raw)
            if len(title) > 10 and authors:
                works.append({
                    "channel": "CH2_VENUE",
                    "subsource": "official_pet2008",
                    "work_id": f"pet2008:{title[:40]}",
                    "year": 2008,
                    "title": title,
                    "venue": "PETS 2008 (Privacy Enhancing Technologies)",
                    "authors_raw": authors,
                    "raw_file": "official_pet2008.html",
                })

    # 3) official_fc02, fc05, fc07, fc08
    # FC 2002: <tr><td><br></td><td> Title </td><td> Authors </td></tr>
    fp02 = os.path.join(RAW_DIR, "official_fc02.html")
    if os.path.exists(fp02):
        txt = open(fp02, errors="ignore").read()
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", txt, re.S | re.I):
            tds = [clean_html_text(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S | re.I)]
            if len(tds) == 3 and not tds[0] and len(tds[1]) > 10 and len(tds[2]) > 3:
                title, auth_raw = tds[1], tds[2]
                if any(x in title.lower() for x in ["break", "lunch", "session", "reception", "dinner", "welcome", "opening", "keynote", "panel"]):
                    continue
                authors = split_author_list(auth_raw)
                if authors:
                    works.append({
                        "channel": "CH2_VENUE",
                        "subsource": "official_fc2002",
                        "work_id": f"fc2002:{title[:40]}",
                        "year": 2002,
                        "title": title,
                        "venue": "Financial Cryptography 2002",
                        "authors_raw": authors,
                        "raw_file": "official_fc02.html",
                    })

    # FC 2005: <a href="pXX.pdf">Title</a>\s*<dd>Authors (Affil)</dd>
    fp05 = os.path.join(RAW_DIR, "official_fc05.html")
    if os.path.exists(fp05):
        txt = open(fp05, errors="ignore").read()
        for m in re.finditer(r'<a[^>]*href="[^"]*\.pdf"[^>]*>(.*?)</a>\s*<dd>(.*?)</dd>', txt, re.S | re.I):
            title = clean_html_text(m.group(1))
            auth_raw = clean_html_text(m.group(2))
            authors = split_author_list(auth_raw)
            if len(title) > 8 and authors:
                works.append({
                    "channel": "CH2_VENUE",
                    "subsource": "official_fc2005",
                    "work_id": f"fc2005:{title[:40]}",
                    "year": 2005,
                    "title": title,
                    "venue": "Financial Cryptography 2005",
                    "authors_raw": authors,
                    "raw_file": "official_fc05.html",
                })

    # FC 2007: <p>\s*<em>Title</em>,\s*Authors...</p>
    fp07 = os.path.join(RAW_DIR, "official_fc07.html")
    if os.path.exists(fp07):
        txt = open(fp07, errors="ignore").read()
        for m in re.finditer(r"<p[^>]*>\s*<em>(.*?)</em>\s*,\s*(.*?)</p>", txt, re.S | re.I):
            title = clean_html_text(m.group(1))
            auth_raw = clean_html_text(m.group(2))
            if any(x in title.lower() for x in ["session", "chair", "break", "lunch", "dinner", "hotel", "registration", "reception"]):
                continue
            authors = split_author_list(auth_raw)
            if len(title) > 8 and authors:
                works.append({
                    "channel": "CH2_VENUE",
                    "subsource": "official_fc2007",
                    "work_id": f"fc2007:{title[:40]}",
                    "year": 2007,
                    "title": title,
                    "venue": "Financial Cryptography 2007",
                    "authors_raw": authors,
                    "raw_file": "official_fc07.html",
                })

    # FC 2008: "Title", Authors (Affil) <br><br>
    fp08 = os.path.join(RAW_DIR, "official_fc08.html")
    if os.path.exists(fp08):
        txt = open(fp08, errors="ignore").read()
        for m in re.finditer(r'"([^"]{10,240})"\s*,\s*(.*?)(?:<br\s*/?>\s*<br\s*/?>|</div>|</td>)', txt, re.S | re.I):
            title = clean_html_text(m.group(1))
            auth_raw = clean_html_text(m.group(2))
            authors = split_author_list(auth_raw)
            if len(title) > 8 and authors:
                works.append({
                    "channel": "CH2_VENUE",
                    "subsource": "official_fc2008",
                    "work_id": f"fc2008:{title[:40]}",
                    "year": 2008,
                    "title": title,
                    "venue": "Financial Cryptography 2008",
                    "authors_raw": authors,
                    "raw_file": "official_fc08.html",
                })

    # 4) Crossref security & privacy papers strictly filtered from cr_venue_pet.json
    cr_path = os.path.join(RAW_DIR, "cr_venue_pet.json")
    if os.path.exists(cr_path):
        cr = json.load(open(cr_path))
        for it in cr.get("message", {}).get("items", []):
            cont = (it.get("container-title") or [""])[0]
            clow = cont.lower()
            if not (
                "security and privacy" in clow
                or "privacy, security and trust" in clow
                or "privacy enhancing technologies" in clow
                or "financial cryptography" in clow
            ):
                continue
            yr = None
            for df in ("published-print", "published-online", "issued", "created"):
                dp = (it.get(df) or {}).get("date-parts")
                if dp and dp[0] and dp[0][0]:
                    yr = int(dp[0][0])
                    break
            if not yr or yr > 2008:
                continue
            title = (it.get("title") or [""])[0].strip()
            if not title or title.lower() in ("front matter", "title page", "table of contents", "author index", "preface", "cover", "copyright"):
                continue
            doi = (it.get("DOI") or "").strip().lower()
            authors_raw = []
            for a in it.get("author") or []:
                nm = f"{a.get('given', '')} {a.get('family', '')}".strip()
                if nm:
                    authors_raw.append(nm)
            if not authors_raw:
                continue
            key = doi or title.lower()
            if key in seen_keys:
                continue
            seen_keys.add(key)
            works.append({
                "channel": "CH2_VENUE",
                "subsource": "crossref_sp_pst",
                "work_id": f"doi:{doi}" if doi else f"cr:{title[:40]}",
                "year": yr,
                "title": title,
                "venue": cont,
                "authors_raw": authors_raw,
                "raw_file": "cr_venue_pet.json",
            })

    return works


def parse_channel3_mit():
    """Parse MIT DSpace 1990-2008 theses (S.B., M.Eng., S.M., Ph.D.) with LC birth years."""
    works = []
    seen_handles = set()
    for p in sorted(glob.glob(os.path.join(RAW_DIR, "mit_mit_*.json"))):
        tag = os.path.basename(p).replace("mit_mit_", "").replace(".json", "")
        data = json.load(open(p))
        objs = data.get("_embedded", {}).get("searchResult", {}).get("_embedded", {}).get("objects", [])
        for obj in objs:
            item = obj.get("_embedded", {}).get("indexableObject", {})
            md = item.get("metadata", {})
            uri = (md.get("dc.identifier.uri") or [{}])[0].get("value", "")
            yr_str = (md.get("dc.date.issued") or [{}])[0].get("value", "")
            yr = parse_year(yr_str)
            if not yr or yr < 1988 or yr > 2008:
                continue
            title = (md.get("dc.title") or [{}])[0].get("value", "").strip()
            authors_raw = [x.get("value", "") for x in (md.get("dc.contributor.author") or []) if x.get("value")]
            degrees = [x.get("value", "") for x in (md.get("dc.description.degree") or []) if x.get("value")]
            depts = [x.get("value", "") for x in (md.get("dc.contributor.department") or []) if x.get("value")]
            if not authors_raw:
                continue
            wid = uri or f"mit:{yr}:{title[:40]}"
            if wid in seen_handles:
                # append tag to existing work
                for w in works:
                    if w["work_id"] == wid and tag not in w["query_tags"]:
                        w["query_tags"].append(tag)
                continue
            seen_handles.add(wid)
            works.append({
                "channel": "CH3_MIT_DSPACE",
                "subsource": f"mit_dspace_{tag}",
                "query_tags": [tag],
                "work_id": wid,
                "year": yr,
                "title": title,
                "venue": f"MIT ({'/'.join(degrees) if degrees else 'Thesis'})",
                "degrees": degrees,
                "departments": depts,
                "institution": "Massachusetts Institute of Technology",
                "authors_raw": authors_raw,
                "raw_file": os.path.basename(p),
            })
    return works


def parse_channel3_putnam():
    """Parse Putnam Mathematical Competition winners (1985-1988, 1994-2000)."""
    works = []
    for p in sorted(glob.glob(os.path.join(RAW_DIR, "putnam_[0-9][0-9][0-9][0-9].html"))):
        yr = int(re.search(r"putnam_(\d{4})\.html", p).group(1))
        txt = open(p, errors="ignore").read()
        # Split by <h3> headings
        sections = re.split(r"<h3[^>]*>(.*?)</h3>", txt, flags=re.S | re.I)
        # sections[0] is preamble; then pairs (heading, body)
        for i in range(1, len(sections) - 1, 2):
            heading = clean_html_text(sections[i])
            body = sections[i + 1]
            hlow = heading.lower()

            if "honorable mention" in hlow and "team" in hlow:
                tier = "Putnam Honorable Mention Team"
                tr_matches = re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S | re.I)
                if tr_matches:
                    for tr in tr_matches:
                        tds = [clean_html_text(x) for x in re.findall(r"<td[^>]*>(.*?)(?=<td|</td|</tr|$)", tr, re.S | re.I)]
                        if len(tds) >= 2 and tds[0] and tds[1]:
                            school = tds[0]
                            for m in split_author_list(tds[1]):
                                works.append({
                                    "channel": "CH3_PUTNAM",
                                    "subsource": f"putnam_{yr}",
                                    "work_id": f"putnam:{yr}:hmteam:{m}",
                                    "year": yr,
                                    "title": f"Putnam {yr} — {tier} ({school})",
                                    "venue": f"Putnam Competition {yr}",
                                    "institution": school,
                                    "putnam_tier": tier,
                                    "authors_raw": [m],
                                    "raw_file": os.path.basename(p),
                                })
                else:
                    for li in re.findall(r"<li[^>]*>(.*?)(?=<li|</ol|</ul|$)", body, re.S | re.I):
                        line = clean_html_text(li)
                        if ":" in line:
                            school, mems = line.split(":", 1)
                            school = school.strip().title() if school.isupper() else school.strip()
                            for m in split_author_list(mems):
                                works.append({
                                    "channel": "CH3_PUTNAM",
                                    "subsource": f"putnam_{yr}",
                                    "work_id": f"putnam:{yr}:hmteam:{m}",
                                    "year": yr,
                                    "title": f"Putnam {yr} — {tier} ({school})",
                                    "venue": f"Putnam Competition {yr}",
                                    "institution": school,
                                    "putnam_tier": tier,
                                    "authors_raw": [m],
                                    "raw_file": os.path.basename(p),
                                })
                continue

            if "winning team" in hlow:
                tier = "Putnam Winning Team"
                # Format A: <TR><TD>rank <TD>school <TD>member1, member2, member3</TR>
                tr_matches = re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S | re.I)
                if tr_matches:
                    for tr in tr_matches:
                        tds = [clean_html_text(x) for x in re.findall(r"<td[^>]*>(.*?)(?=<td|</td|</tr|$)", tr, re.S | re.I)]
                        if len(tds) >= 3:
                            school = tds[1]
                            members = split_author_list(tds[2])
                            for m in members:
                                works.append({
                                    "channel": "CH3_PUTNAM",
                                    "subsource": f"putnam_{yr}",
                                    "work_id": f"putnam:{yr}:team:{m}",
                                    "year": yr,
                                    "title": f"Putnam {yr} — {tier} ({school})",
                                    "venue": f"Putnam Competition {yr}",
                                    "institution": school,
                                    "putnam_tier": tier,
                                    "authors_raw": [m],
                                    "raw_file": os.path.basename(p),
                                })
                else:
                    # Format B (1994+): <LI> SCHOOL: m1, m2, m3
                    for li in re.findall(r"<li[^>]*>(.*?)(?=<li|</ol|</ul|$)", body, re.S | re.I):
                        line = clean_html_text(li)
                        if ":" in line:
                            school, mems = line.split(":", 1)
                            school = school.strip().title() if school.isupper() else school.strip()
                            for m in split_author_list(mems):
                                works.append({
                                    "channel": "CH3_PUTNAM",
                                    "subsource": f"putnam_{yr}",
                                    "work_id": f"putnam:{yr}:team:{m}",
                                    "year": yr,
                                    "title": f"Putnam {yr} — {tier} ({school})",
                                    "venue": f"Putnam Competition {yr}",
                                    "institution": school,
                                    "putnam_tier": tier,
                                    "authors_raw": [m],
                                    "raw_file": os.path.basename(p),
                                })
            elif any(k in hlow for k in ["fellow", "next", "honorable mention"]):
                if "fellow" in hlow:
                    tier = "Putnam Fellow (Top 5-6)"
                elif "next" in hlow:
                    tier = "Putnam Top ~25"
                else:
                    tier = "Putnam Honorable Mention"

                tr_matches = re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S | re.I)
                if tr_matches:
                    for tr in tr_matches:
                        tds = [clean_html_text(x) for x in re.findall(r"<td[^>]*>(.*?)(?=<td|</td|</tr|$)", tr, re.S | re.I)]
                        # Detect two-column "NAME, School" table (1995-2000 Honorable Mentions)
                        if any("," in td for td in tds):
                            for td in tds:
                                if "," in td:
                                    name, school = td.split(",", 1)
                                    name, school = name.strip(), school.strip()
                                    if name:
                                        works.append({
                                            "channel": "CH3_PUTNAM",
                                            "subsource": f"putnam_{yr}",
                                            "work_id": f"putnam:{yr}:{tier}:{name}",
                                            "year": yr,
                                            "title": f"Putnam {yr} — {tier} ({school})",
                                            "venue": f"Putnam Competition {yr}",
                                            "institution": school,
                                            "putnam_tier": tier,
                                            "authors_raw": [name],
                                            "raw_file": os.path.basename(p),
                                        })
                        elif len(tds) >= 2 and tds[0]:
                            name = tds[0]
                            school = tds[1]
                            works.append({
                                "channel": "CH3_PUTNAM",
                                "subsource": f"putnam_{yr}",
                                "work_id": f"putnam:{yr}:{tier}:{name}",
                                "year": yr,
                                "title": f"Putnam {yr} — {tier} ({school})",
                                "venue": f"Putnam Competition {yr}",
                                "institution": school,
                                "putnam_tier": tier,
                                "authors_raw": [name],
                                "raw_file": os.path.basename(p),
                            })
                else:
                    # Format B: <LI> NAME, School
                    for li in re.findall(r"<li[^>]*>(.*?)(?=<li|</ul|</ol|$)", body, re.S | re.I):
                        line = clean_html_text(li)
                        if "," in line:
                            name, school = line.split(",", 1)
                            name = name.strip()
                            school = school.strip()
                            if name:
                                works.append({
                                    "channel": "CH3_PUTNAM",
                                    "subsource": f"putnam_{yr}",
                                    "work_id": f"putnam:{yr}:{tier}:{name}",
                                    "year": yr,
                                    "title": f"Putnam {yr} — {tier} ({school})",
                                    "venue": f"Putnam Competition {yr}",
                                    "institution": school,
                                    "putnam_tier": tier,
                                    "authors_raw": [name],
                                    "raw_file": os.path.basename(p),
                                })
    return works


def parse_channel5_arxiv():
    """Parse arXiv 1993-2008 Atom XML files."""
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    works = []
    seen_ids = set()
    for p in sorted(glob.glob(os.path.join(RAW_DIR, "arxiv_*.xml"))):
        tag = os.path.basename(p).replace("arxiv_", "").replace(".xml", "")
        tree = ET.parse(p)
        root = tree.getroot()
        for entry in root.findall("a:entry", ns):
            eid = (entry.findtext("a:id", "", ns) or "").strip()
            pub = (entry.findtext("a:published", "", ns) or "").strip()
            yr = parse_year(pub[:4])
            if not yr or yr > 2008:
                continue
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
            pcat_el = entry.find("arxiv:primary_category", ns)
            pcat = pcat_el.attrib.get("term", "") if pcat_el is not None else ""
            cats = [c.attrib.get("term", "") for c in entry.findall("a:category", ns)]
            authors = [
                (au.findtext("a:name", "", ns) or "").strip()
                for au in entry.findall("a:author", ns)
            ]
            authors = [a for a in authors if a]
            if not authors:
                continue
            if eid in seen_ids:
                for w in works:
                    if w["work_id"] == eid and tag not in w["query_tags"]:
                        w["query_tags"].append(tag)
                continue
            seen_ids.add(eid)
            works.append({
                "channel": "CH5_ARXIV",
                "subsource": f"arxiv_{tag}",
                "query_tags": [tag],
                "work_id": eid,
                "year": yr,
                "title": title,
                "venue": f"arXiv:{pcat}" if pcat else "arXiv",
                "categories": cats,
                "authors_raw": authors,
                "raw_file": os.path.basename(p),
            })
    return works


def parse_existing_repo_dossiers():
    """
    Parse verified PhD rows from 01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md
    and P2P shortlist names from 01-profile-and-synthesis/p2p-developer-shortlist.md + 02-p2p-candidates/ filenames.
    """
    works = []
    repo_audited_keys = {}  # canonical_key -> repo_tag

    # 1) 11-university PhD master file (header-aware parser across all ~60 tables)
    phd_path = os.path.join(
        REPO_DIR,
        "01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md",
    )
    if os.path.exists(phd_path):
        lines = open(phd_path, errors="ignore").read().splitlines()
        cur_heading = ""
        header_map = None
        seen_phd_keys = set()
        for idx, line in enumerate(lines):
            if line.startswith("#"):
                cur_heading = line.lstrip("# ").strip()
                header_map = None
                continue
            if not line.startswith("|"):
                header_map = None
                continue
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            # Detect table header row
            if idx + 1 < len(lines) and lines[idx + 1].startswith("|") and "---" in lines[idx + 1]:
                h_lower = [c.lower() for c in cols]
                name_i = next((i for i, h in enumerate(h_lower) if any(k in h for k in ["人物", "作者", "author", "姓名"])), None)
                yr_i = next((i for i, h in enumerate(h_lower) if any(k in h for k in ["年份", "submitted", "日期"])), None)
                sch_i = next((i for i, h in enumerate(h_lower) if any(k in h for k in ["学校", "院校", "机构"])), None)
                top_i = next((i for i, h in enumerate(h_lower) if any(k in h for k in ["题目", "题名", "论文", "方向", "title"])), None)
                bir_i = next((i for i, h in enumerate(h_lower) if "出生年" in h and "区间" not in h), None)
                header_map = (name_i, yr_i, sch_i, top_i, bir_i) if name_i is not None else None
                continue
            if all(re.match(r"^:?-+:?$", c.replace(" ", "")) for c in cols):
                continue
            if not header_map:
                continue
            name_i, yr_i, sch_i, top_i, bir_i = header_map
            if name_i >= len(cols):
                continue
            name_cell = re.sub(r"\*+|`", "", cols[name_i]).strip()
            clean_name = re.sub(r"[（(][^）)]*[）)]", "", name_cell).strip()
            disp, key, _ = parse_person_name(clean_name)
            if not key:
                continue

            yr = None
            if yr_i is not None and yr_i < len(cols):
                yr_m = re.search(r"(19[89]\d|200\d|201[0-2])", cols[yr_i])
                if yr_m:
                    yr = int(yr_m.group(1))
            if yr and yr > 2009:
                continue

            school = ""
            if sch_i is not None and sch_i < len(cols):
                school = re.sub(r"\*+", "", cols[sch_i]).strip()
            else:
                # Infer school from nearest markdown heading
                for s_kw in ["MIT", "Stanford", "Berkeley", "CMU", "Cornell", "Princeton", "NYU", "Cambridge", "ETH", "Saarland", "MPI", "Washington", "Waterloo", "Oxford", "Columbia", "UCSD"]:
                    if s_kw.lower() in cur_heading.lower():
                        school = s_kw
                        break

            topic = re.sub(r"\*+", "", cols[top_i]).strip() if (top_i is not None and top_i < len(cols)) else ""
            birth_yr = None
            if bir_i is not None and bir_i < len(cols):
                by_m = re.search(r"\b(19[5-8]\d)\b", cols[bir_i])
                if by_m:
                    birth_yr = int(by_m.group(1))

            if key not in repo_audited_keys:
                repo_audited_keys[key] = f"PhD_Audit({school or '11Univ'}, {yr or '?'})"
            if key in seen_phd_keys:
                continue
            seen_phd_keys.add(key)
            works.append({
                "channel": "CH3_REPO_PHD",
                "subsource": "repo_11univ_phd_master",
                "work_id": f"repo_phd:{key}:{yr or 'nd'}",
                "year": yr,
                "title": f"{school or '11-Univ'} PhD ({yr or '?'}): {topic[:140]}",
                "venue": f"{school or '11-Univ'} PhD",
                "institution": school,
                "verified_birth_year": birth_yr,
                "authors_raw": [clean_name],
                "raw_file": "01-profile-and-synthesis/bitcoin-prehistory-findings/current-findings-and-conclusions.md",
            })

    # 2) P2P developer shortlist
    p2p_path = os.path.join(REPO_DIR, "01-profile-and-synthesis/p2p-developer-shortlist.md")
    if os.path.exists(p2p_path):
        for line in open(p2p_path, errors="ignore"):
            if not line.startswith("|"):
                continue
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) >= 4 and re.match(r"^\d+$", cols[0]):
                nm = re.sub(r"\*+", "", cols[1]).strip()
                nm = re.sub(r"[（(][^）)]*[）)]", "", nm).strip()
                disp, key, _ = parse_person_name(nm)
                if key:
                    repo_audited_keys[key] = f"P2P_Shortlist({cols[2][:40]})"

    # 3) Named verification files in 02-p2p-candidates/
    for root, _, files in os.walk(os.path.join(REPO_DIR, "02-p2p-candidates")):
        for f in files:
            if f.endswith("-verification.md"):
                slug = f.replace("-verification.md", "")
                parts = slug.split("-")
                if len(parts) == 2:
                    guess = f"{parts[0].title()} {parts[1].title()}"
                    _, key, _ = parse_person_name(guess)
                    if key and key not in repo_audited_keys:
                        repo_audited_keys[key] = f"P2P_File({f})"

    return works, repo_audited_keys


def build_pool():
    ch1 = parse_channel1_citations()
    ch2_ep = parse_channel2_eprint()
    ch2_vn = parse_channel2_venues()
    ch3_mit = parse_channel3_mit()
    ch3_put = parse_channel3_putnam()
    ch3_phd, repo_audited = parse_existing_repo_dossiers()
    ch5_ax = parse_channel5_arxiv()

    all_works = ch1 + ch2_ep + ch2_vn + ch3_mit + ch3_put + ch3_phd + ch5_ax

    people = {}

    for w in all_works:
        ch = w["channel"]
        yr = w.get("year")
        title = w.get("title") or ""
        venue = w.get("venue") or ""
        inst = w.get("institution") or ""

        for raw_a in w.get("authors_raw") or []:
            disp, key, lc_by = parse_person_name(raw_a)
            if not key:
                continue

            if key not in people:
                people[key] = {
                    "canonical_key": key,
                    "display_name": disp,
                    "name_variants": set(),
                    "channels": set(),
                    "subsources": set(),
                    "years": [],
                    "institutions": set(),
                    "degrees": set(),
                    "putnam_years": [],
                    "putnam_tiers": set(),
                    "citation_seeds": set(),
                    "arxiv_tags": set(),
                    "mit_tags": set(),
                    "eprint_total": 0,
                    "eprint_topic": 0,
                    "domain_flags": {
                        "crypto": False,
                        "monetary": False,
                        "probability": False,
                        "systems_p2p": False,
                    },
                    "verified_birth_year": None,
                    "birth_year_source": "",
                    "in_existing_repo": key in repo_audited,
                    "existing_repo_ref": repo_audited.get(key, ""),
                    "works": [],
                }

            p = people[key]
            # Prefer longer/better-capitalized display name
            if len(disp) > len(p["display_name"]):
                p["display_name"] = disp
            p["name_variants"].add(raw_a.strip())
            p["channels"].add(ch)
            p["subsources"].add(w["subsource"])
            if yr:
                p["years"].append(yr)
            if inst:
                p["institutions"].add(inst)
            for deg in w.get("degrees") or []:
                p["degrees"].add(deg)

            if lc_by and not p["verified_birth_year"]:
                p["verified_birth_year"] = lc_by
                p["birth_year_source"] = "MIT_DSpace_LC_Authority"
            if w.get("verified_birth_year") and not p["verified_birth_year"]:
                p["verified_birth_year"] = w["verified_birth_year"]
                p["birth_year_source"] = "Repo_PhD_Master"

            if ch == "CH3_PUTNAM":
                p["putnam_years"].append(yr)
                if w.get("putnam_tier"):
                    p["putnam_tiers"].add(w["putnam_tier"])
                p["domain_flags"]["probability"] = True  # elite math/combinatorics/prob
            elif ch == "CH1_CITATION":
                for sd in w.get("seeds") or []:
                    p["citation_seeds"].add(sd)
                p["domain_flags"]["crypto"] = True
            elif ch == "CH2_EPRINT":
                p["eprint_total"] += 1
                if w.get("topic_match"):
                    p["eprint_topic"] += 1
                p["domain_flags"]["crypto"] = True
            elif ch == "CH5_ARXIV":
                for qt in w.get("query_tags") or []:
                    p["arxiv_tags"].add(qt)
                if "prob_econ" in (w.get("query_tags") or []):
                    p["domain_flags"]["probability"] = True
                if "cscr_cash_p2p" in (w.get("query_tags") or []) or "cscr_ecc_anon" in (w.get("query_tags") or []):
                    p["domain_flags"]["crypto"] = True
            elif ch == "CH3_MIT_DSPACE":
                for qt in w.get("query_tags") or []:
                    p["mit_tags"].add(qt)

            # Content-based domain flags
            blob = f"{title} {venue}"
            if CRYPTO_RE.search(blob):
                p["domain_flags"]["crypto"] = True
            if MONETARY_RE.search(blob):
                p["domain_flags"]["monetary"] = True
            if PROB_RE.search(blob):
                p["domain_flags"]["probability"] = True
            if SYSTEMS_P2P_RE.search(blob):
                p["domain_flags"]["systems_p2p"] = True

            # Deduplicate identical work_id on person
            if not any(x["work_id"] == w["work_id"] for x in p["works"]):
                p["works"].append({
                    "channel": ch,
                    "subsource": w["subsource"],
                    "work_id": w["work_id"],
                    "year": yr,
                    "title": title,
                    "venue": venue,
                    "raw_file": w["raw_file"],
                })

    # Post-process serializable records
    pool_list = []
    for key, p in people.items():
        yrs = sorted(set(p["years"]))
        put_yrs = sorted(set(p["putnam_years"]))
        # Birth-year estimate window
        est_birth_min = None
        est_birth_max = None
        if p["verified_birth_year"]:
            est_birth_min = p["verified_birth_year"]
            est_birth_max = p["verified_birth_year"]
        elif put_yrs:
            # Putnam is strictly for undergrads (typically age 18-22)
            # If they won in multiple years [y_first, y_last], birth is roughly [y_last - 22, y_first - 17]
            est_birth_min = max(put_yrs) - 22
            est_birth_max = min(put_yrs) - 17

        # Distinct strategic channels (grouping CH2_EPRINT + CH2_VENUE as CH2_CRYPTO_VENUES for multi-channel count, while keeping raw tags)
        macro_channels = set()
        for c in p["channels"]:
            if c == "CH1_CITATION":
                macro_channels.add("CH1_Citation")
            elif c in ("CH2_EPRINT", "CH2_VENUE"):
                macro_channels.add("CH2_CryptoVenue")
            elif c == "CH3_MIT_DSPACE":
                macro_channels.add("CH3_MIT_Thesis")
            elif c == "CH3_PUTNAM":
                macro_channels.add("CH3_Putnam")
            elif c == "CH3_REPO_PHD":
                macro_channels.add("CH3_11Univ_PhD")
            elif c == "CH5_ARXIV":
                macro_channels.add("CH5_arXiv")

        dom_count = sum(1 for v in p["domain_flags"].values() if v)

        rec = {
            "canonical_key": key,
            "display_name": p["display_name"],
            "name_variants": sorted(p["name_variants"]),
            "channels": sorted(p["channels"]),
            "macro_channels": sorted(macro_channels),
            "macro_channel_count": len(macro_channels),
            "subsources": sorted(p["subsources"]),
            "work_count": len(p["works"]),
            "first_year": yrs[0] if yrs else None,
            "last_year": yrs[-1] if yrs else None,
            "institutions": sorted(p["institutions"]),
            "degrees": sorted(p["degrees"]),
            "putnam_years": put_yrs,
            "putnam_tiers": sorted(p["putnam_tiers"]),
            "citation_seeds": sorted(p["citation_seeds"]),
            "arxiv_tags": sorted(p["arxiv_tags"]),
            "mit_tags": sorted(p["mit_tags"]),
            "eprint_total": p["eprint_total"],
            "eprint_topic": p["eprint_topic"],
            "domain_flags": p["domain_flags"],
            "domain_count": dom_count,
            "verified_birth_year": p["verified_birth_year"],
            "birth_year_source": p["birth_year_source"],
            "est_birth_min": est_birth_min,
            "est_birth_max": est_birth_max,
            "in_existing_repo": p["in_existing_repo"],
            "existing_repo_ref": p["existing_repo_ref"],
            "works": sorted(p["works"], key=lambda x: (x["year"] or 9999, x["work_id"])),
        }
        pool_list.append(rec)

    pool_list.sort(key=lambda r: (-r["macro_channel_count"], -r["domain_count"], r["work_count"], r["canonical_key"]))

    # Save JSON outputs
    with open(os.path.join(DATA_DIR, "stage1_works.json"), "w") as f:
        json.dump(all_works, f, indent=2, ensure_ascii=False)
    with open(os.path.join(DATA_DIR, "stage1_pool.json"), "w") as f:
        json.dump(pool_list, f, indent=2, ensure_ascii=False)

    # Save flat CSV
    csv_fields = [
        "canonical_key", "display_name", "macro_channel_count", "macro_channels",
        "domain_count", "crypto", "monetary", "probability", "systems_p2p",
        "work_count", "first_year", "last_year", "verified_birth_year",
        "est_birth_min", "est_birth_max", "institutions", "degrees",
        "putnam_years", "citation_seeds", "eprint_total", "eprint_topic",
        "in_existing_repo", "existing_repo_ref", "sample_title",
    ]
    with open(os.path.join(DATA_DIR, "stage1_pool.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in pool_list:
            w.writerow({
                "canonical_key": r["canonical_key"],
                "display_name": r["display_name"],
                "macro_channel_count": r["macro_channel_count"],
                "macro_channels": ";".join(r["macro_channels"]),
                "domain_count": r["domain_count"],
                "crypto": int(r["domain_flags"]["crypto"]),
                "monetary": int(r["domain_flags"]["monetary"]),
                "probability": int(r["domain_flags"]["probability"]),
                "systems_p2p": int(r["domain_flags"]["systems_p2p"]),
                "work_count": r["work_count"],
                "first_year": r["first_year"] or "",
                "last_year": r["last_year"] or "",
                "verified_birth_year": r["verified_birth_year"] or "",
                "est_birth_min": r["est_birth_min"] or "",
                "est_birth_max": r["est_birth_max"] or "",
                "institutions": "; ".join(r["institutions"]),
                "degrees": ";".join(r["degrees"]),
                "putnam_years": ";".join(map(str, r["putnam_years"])),
                "citation_seeds": ";".join(r["citation_seeds"]),
                "eprint_total": r["eprint_total"],
                "eprint_topic": r["eprint_topic"],
                "in_existing_repo": int(r["in_existing_repo"]),
                "existing_repo_ref": r["existing_repo_ref"],
                "sample_title": r["works"][0]["title"][:120] if r["works"] else "",
            })

    # Compute summary stats
    ch_work_counts = Counter(w["channel"] for w in all_works)
    ch_people_counts = Counter()
    macro_counts = Counter()
    overlap_pairs = Counter()
    for r in pool_list:
        for c in r["channels"]:
            ch_people_counts[c] += 1
        macro_counts[r["macro_channel_count"]] += 1
        mcs = r["macro_channels"]
        for i in range(len(mcs)):
            for j in range(i + 1, len(mcs)):
                overlap_pairs[f"{mcs[i]} ∩ {mcs[j]}"] += 1

    summary = {
        "total_works_parsed": len(all_works),
        "total_unique_persons": len(pool_list),
        "works_by_channel": dict(ch_work_counts),
        "persons_by_channel": dict(ch_people_counts),
        "persons_by_macro_channel_count": dict(sorted(macro_counts.items())),
        "pairwise_overlaps": dict(overlap_pairs.most_common()),
        "verified_birth_year_count": sum(1 for r in pool_list if r["verified_birth_year"]),
        "putnam_birth_window_count": sum(1 for r in pool_list if r["putnam_years"]),
        "in_existing_repo_count": sum(1 for r in pool_list if r["in_existing_repo"]),
        "net_new_persons_count": sum(1 for r in pool_list if not r["in_existing_repo"]),
        "top_multi_channel_sample": [
            {
                "name": r["display_name"],
                "macro_channels": r["macro_channels"],
                "work_count": r["work_count"],
                "years": [r["first_year"], r["last_year"]],
                "birth": r["verified_birth_year"] or (f"{r['est_birth_min']}-{r['est_birth_max']}" if r["est_birth_min"] else None),
                "in_repo": r["in_existing_repo"],
            }
            for r in pool_list[:40]
        ],
    }
    with open(os.path.join(DATA_DIR, "stage1_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print(json.dumps({k: v for k, v in summary.items() if k != "top_multi_channel_sample"}, indent=2, ensure_ascii=False))
    print("\n=== TOP 35 MULTI-CHANNEL INTERSECTIONS ===")
    for x in summary["top_multi_channel_sample"][:35]:
        print(f"  {x['name']:28s} | {len(x['macro_channels'])}ch {x['macro_channels']} | works={x['work_count']:2d} | yrs={x['years']} | birth={x['birth']} | in_repo={x['in_repo']}")


if __name__ == "__main__":
    build_pool()
