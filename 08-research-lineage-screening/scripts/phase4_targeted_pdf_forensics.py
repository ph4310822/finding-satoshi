#!/usr/bin/env python3
"""
Phase 4 Targeted Primary-Source PDF & Prose Forensics for Top 9 Net-New V4 Finalists.
Queries IACR ePrint Archive + arXiv API (+ known direct URLs) for 1993-2010 primary PDFs
(prioritizing solo-authored works), downloads & hashes each PDF (SHA-256), and extracts:
  1. PDF Producer / Creator / CreationDate / Fonts
  2. Implementation tokens (C++, Windows, Win32, OpenSSL, Java, Linux, prototype)
  3. Arrow-of-Time prose metrics (cannot vs can not, UK vs US spelling, e-mail vs email, doubled-word typos)
"""
import csv
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
PDF_DIR = f"{BASE}/raw/phase4_pdfs"
os.makedirs(PDF_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; satoshi-v4-phase4-audit/1.0; mailto:daniel.satoshi.audit@example.org)"}

FINALISTS = [
    {"name": "John Malone-Lee", "eprint_q": "Malone-Lee", "arxiv_q": "Malone-Lee", "direct_urls": []},
    {"name": "David Soldera", "eprint_q": "Soldera", "arxiv_q": "Soldera", "direct_urls": [
        "https://eprint.iacr.org/2002/008.pdf",
        "https://arxiv.org/pdf/cs/0202010.pdf",
    ]},
    {"name": "Nick Howgrave-Graham", "eprint_q": "Howgrave-Graham", "arxiv_q": "Howgrave-Graham", "direct_urls": []},
    {"name": "David Jao", "eprint_q": "David Jao", "arxiv_q": "Jao_D", "direct_urls": [
        "https://arxiv.org/pdf/math/0411378.pdf",
    ]},
    {"name": "Yair Frankel", "eprint_q": "Yair Frankel", "arxiv_q": "Frankel_Y", "direct_urls": [
        "https://link.springer.com/content/pdf/10.1007/3-540-44750-4_18.pdf",
        "https://link.springer.com/content/pdf/10.1007/3-540-44750-4_23.pdf",
    ]},
    {"name": "Peter S. Gemmell", "eprint_q": "Gemmell", "arxiv_q": "Gemmell_P", "direct_urls": [
        "https://link.springer.com/content/pdf/10.1007/s00145-001-0017-4.pdf",
    ]},
    {"name": "Ilya Mironov", "eprint_q": "Mironov", "arxiv_q": "Mironov_I", "direct_urls": []},
    {"name": "Kevin Lai", "eprint_q": "Kevin Lai", "arxiv_q": "Lai_K", "direct_urls": [
        "https://arxiv.org/pdf/cs/0412038.pdf",
        "https://arxiv.org/pdf/cs/0404013.pdf",
        "https://arxiv.org/pdf/cs/0502027.pdf",
    ]},
    {"name": "John R. Douceur", "eprint_q": "Douceur", "arxiv_q": "Douceur", "direct_urls": [
        "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/01/IPTPS2002.pdf",
    ]},
]

RE_META_PROD = re.compile(rb"/Producer\s*\(([^)]{1,200})\)")
RE_META_CREA = re.compile(rb"/Creator\s*\(([^)]{1,200})\)")
RE_META_DATE = re.compile(rb"/CreationDate\s*\(([^)]{1,80})\)")
RE_FONT = re.compile(rb"/BaseFont\s*/([A-Za-z0-9_+.-]{2,60})")
RE_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.S)
RE_PDF_STR = re.compile(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)")

IMPL_PATTERNS = {
    "cpp": re.compile(r"\bC\+\+\b|\bVisual\s+C\b|\bMSVC\b", re.I),
    "windows": re.compile(r"\b(Windows\s*(?:XP|2000|NT|98|95|Vista|32)?|Win32|Winsock|MSVC|Visual\s+Studio|MFC|wxWidgets)\b", re.I),
    "crypto_lib": re.compile(r"\b(OpenSSL|Berkeley\s*DB|Crypto\+\+|MIRACL|NTL|GMP|ECDSA|secp256k1|SHA-?256|RIPEMD)\b", re.I),
    "proto": re.compile(r"\b(prototype|implemented\s+in|our\s+implementation|simulator|benchmark|C\s+implementation)\b", re.I),
    "alt_stack": re.compile(r"\b(Java|OCaml|Haskell|Python|Linux|FreeBSD|Solaris|Magma|PARI)\b", re.I),
}

RE_CANNOT = re.compile(r"\bcannot\b", re.I)
RE_CAN_NOT = re.compile(r"\bcan\s+not\b", re.I)
RE_EMAIL_H = re.compile(r"\be-mail\b", re.I)
RE_EMAIL_P = re.compile(r"\bemail\b", re.I)
RE_UK = re.compile(r"\b(colour|behaviour|neighbour|favour|honour|centre|optimise|optimised|realise|analyse|analysed|catalogue|programme|modelling|labelled|minimise|generalise|standardise|initialise)\b", re.I)
RE_US = re.compile(r"\b(color|behavior|neighbor|favor|honor|center|optimize|optimized|realize|analyze|analyzed|catalog|modeling|labeled|minimize|generalize|standardize|initialize)\b", re.I)
RE_DBL = re.compile(r"\b(the\s+the|of\s+of|to\s+to|in\s+in|is\s+is|and\s+and|for\s+for|that\s+that|we\s+we)\b", re.I)


def fetch_url(url, timeout=16, max_bytes=6_000_000):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read(max_bytes + 1)
        if len(data) > max_bytes:
            return None
        return data


def search_eprint(query):
    """Query IACR ePrint Archive HTML search and extract pre-2011 paper IDs + titles + authors."""
    url = "https://eprint.iacr.org/search?q=" + urllib.parse.quote(query)
    try:
        html = fetch_url(url, timeout=16).decode("utf-8", errors="replace")
    except Exception as e:
        return []
    # Match entries like href="/2003/123"
    ids = re.findall(r'href="/((?:199\d|200\d|2010)/\d{3,4})"', html)
    # Deduplicate preserving order
    out = []
    seen = set()
    for pid in ids:
        if pid not in seen:
            seen.add(pid)
            out.append(pid)
    return out[:6]


def fetch_eprint_meta(pid):
    try:
        html = fetch_url(f"https://eprint.iacr.org/{pid}", timeout=14).decode("utf-8", errors="replace")
        tm = re.search(r"<h3[^>]*>(.*?)</h3>", html, re.S)
        title = re.sub(r"<[^>]+>", "", tm.group(1)).strip() if tm else ""
        am = re.search(r'class="fst-italic"[^>]*>(.*?)</p>', html, re.S)
        authors = re.sub(r"<[^>]+>", "", am.group(1)).strip() if am else ""
        # Check if solo author
        solo = (" and " not in authors.lower()) and ("," not in authors)
        return {"pid": pid, "title": title[:120], "authors": authors[:120], "solo": solo, "pdf_url": f"https://eprint.iacr.org/{pid}.pdf"}
    except Exception:
        return {"pid": pid, "title": "", "authors": "", "solo": False, "pdf_url": f"https://eprint.iacr.org/{pid}.pdf"}


def search_arxiv(author_q):
    url = f"http://export.arxiv.org/api/query?search_query=au:{urllib.parse.quote(author_q)}&start=0&max_results=10&sortBy=submittedDate&sortOrder=ascending"
    try:
        xml_b = fetch_url(url, timeout=16)
        root = ET.fromstring(xml_b)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        out = []
        for entry in root.findall("a:entry", ns):
            pub = (entry.findtext("a:published", "", ns) or "")[:4]
            if not pub.isdigit() or int(pub) > 2011:
                continue
            eid = entry.findtext("a:id", "", ns)
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
            auths = [au.findtext("a:name", "", ns) for au in entry.findall("a:author", ns)]
            pdf_url = eid.replace("/abs/", "/pdf/") + ".pdf"
            out.append({"year": int(pub), "title": title[:120], "authors": ", ".join(auths), "solo": len(auths) == 1, "pdf_url": pdf_url})
        return out[:4]
    except Exception:
        return []


def analyze_pdf(data):
    prod = (RE_META_PROD.search(data).group(1).decode("latin1", errors="ignore").strip() if RE_META_PROD.search(data) else "")
    crea = (RE_META_CREA.search(data).group(1).decode("latin1", errors="ignore").strip() if RE_META_CREA.search(data) else "")
    cdate = (RE_META_DATE.search(data).group(1).decode("latin1", errors="ignore").strip() if RE_META_DATE.search(data) else "")
    fonts = sorted(set(f.decode("latin1", errors="ignore") for f in RE_FONT.findall(data)))[:10]

    chunks = []
    for sm in RE_STREAM.finditer(data):
        raw_s = sm.group(1)
        txt_bytes = None
        try:
            txt_bytes = zlib.decompress(raw_s)
        except Exception:
            if b"Tj" in raw_s or b"TJ" in raw_s:
                txt_bytes = raw_s
        if not txt_bytes:
            continue
        if b"Tj" in txt_bytes or b"TJ" in txt_bytes or b"BT" in txt_bytes:
            parts = []
            for pm in RE_PDF_STR.finditer(txt_bytes):
                s = pm.group(1).replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
                parts.append(s.decode("latin1", errors="ignore"))
            if parts:
                chunks.append(" ".join(parts))
        if sum(len(c) for c in chunks) > 260_000:
            break

    full_text = re.sub(r"\s+", " ", " ".join(chunks))
    hits = {k: sorted(set(x.group(0) for x in pat.finditer(full_text)))[:10] for k, pat in IMPL_PATTERNS.items()}

    n_cannot = len(RE_CANNOT.findall(full_text))
    n_can_not = len(RE_CAN_NOT.findall(full_text))
    n_em_h = len(RE_EMAIL_H.findall(full_text))
    n_em_p = len(RE_EMAIL_P.findall(full_text))
    uk_words = [x.group(0).lower() for x in RE_UK.finditer(full_text)]
    us_words = [x.group(0).lower() for x in RE_US.finditer(full_text)]
    dbl_hits = [x.group(0).lower() for x in RE_DBL.finditer(full_text)]

    meta_all = (prod + " " + crea + " " + " ".join(fonts)).lower()
    win_meta = any(k in meta_all for k in ["openoffice", "microsoft", "word", "windows", "miktex", "timesnewroman", "arial", "acrobat"])

    return {
        "producer": prod[:90],
        "creator": crea[:90],
        "creation_date": cdate[:40],
        "fonts": ";".join(fonts[:6]),
        "win_office_meta": win_meta,
        "extracted_chars": len(full_text),
        "impl_cpp": ";".join(hits["cpp"]),
        "impl_windows": ";".join(hits["windows"]),
        "impl_crypto_lib": ";".join(hits["crypto_lib"]),
        "impl_proto": ";".join(hits["proto"]),
        "alt_stack": ";".join(hits["alt_stack"]),
        "cannot": n_cannot,
        "can_not": n_can_not,
        "email_hyph": n_em_h,
        "email_plain": n_em_p,
        "uk_count": len(uk_words),
        "uk_sample": ";".join(sorted(set(uk_words))[:8]),
        "us_count": len(us_words),
        "us_sample": ";".join(sorted(set(us_words))[:8]),
        "doubled_words": len(dbl_hits),
        "doubled_sample": ";".join(dbl_hits[:6]),
    }


def main():
    results = []
    for fin in FINALISTS:
        name = fin["name"]
        print(f"\n=== Auditing {name} ===", flush=True)
        cand_pdfs = []
        # 1. ePrint
        pids = search_eprint(fin["eprint_q"])
        for pid in pids[:4]:
            meta = fetch_eprint_meta(pid)
            # Filter to ensure target surname actually in authors
            surname = name.split()[-1].lower()
            if surname in meta["authors"].lower() or not meta["authors"]:
                cand_pdfs.append(meta)
            time.sleep(0.2)
        # 2. arXiv
        for ax in search_arxiv(fin["arxiv_q"]):
            surname = name.split()[-1].lower()
            if surname in ax["authors"].lower():
                cand_pdfs.append({"pid": f"arXiv:{ax['year']}", "title": ax["title"], "authors": ax["authors"], "solo": ax["solo"], "pdf_url": ax["pdf_url"]})
        # 3. Direct URLs
        for du in fin["direct_urls"]:
            cand_pdfs.append({"pid": "direct", "title": du.split("/")[-1], "authors": name, "solo": False, "pdf_url": du})

        # Prioritize solo-authored papers first!
        cand_pdfs.sort(key=lambda x: (0 if x["solo"] else 1))
        print(f"  Found {len(cand_pdfs)} candidate primary PDFs (solo={sum(1 for x in cand_pdfs if x['solo'])})", flush=True)

        parsed_docs = []
        seen_urls = set()
        for cp in cand_pdfs:
            if len(parsed_docs) >= 3:
                break
            u = cp["pdf_url"]
            if u in seen_urls:
                continue
            seen_urls.add(u)
            try:
                data = fetch_url(u, timeout=18)
                if not data or not data.startswith(b"%PDF"):
                    continue
                sha = hashlib.sha256(data).hexdigest()
                safe = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
                fpath = f"{PDF_DIR}/{safe}_{sha[:10]}.pdf"
                open(fpath, "wb").write(data)
                fx = analyze_pdf(data)
                fx.update({
                    "candidate": name,
                    "pid": cp["pid"],
                    "title": cp["title"],
                    "authors": cp["authors"],
                    "solo": cp["solo"],
                    "pdf_url": u,
                    "sha256": sha,
                    "local_path": fpath,
                })
                parsed_docs.append(fx)
                print(f"  [OK] {cp['pid']} solo={cp['solo']} chars={fx['extracted_chars']} cannot/can_not={fx['cannot']}/{fx['can_not']} uk/us={fx['uk_count']}/{fx['us_count']} dbl={fx['doubled_words']} prod='{fx['producer'][:38]}' cpp='{fx['impl_cpp']}' win='{fx['impl_windows']}'", flush=True)
            except Exception as e:
                print(f"  [SKIP] {u}: {type(e).__name__}", flush=True)
            time.sleep(0.25)

        results.append({"candidate": name, "docs_parsed": len(parsed_docs), "docs": parsed_docs})

    out_json = f"{BASE}/data/phase4_targeted_pdf_forensics.json"
    with open(out_json, "w") as f:
        json.dump(results, f, indent=2)

    flat = [d for r in results for d in r["docs"]]
    if flat:
        out_csv = f"{BASE}/data/phase4_targeted_pdf_forensics.csv"
        with open(out_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(flat[0].keys()))
            w.writeheader()
            w.writerows(flat)
    print(f"\n=== PHASE 4 TARGETED PDF FORENSICS COMPLETE: {len(flat)} primary PDFs hashed & analyzed ===")


if __name__ == "__main__":
    main()
