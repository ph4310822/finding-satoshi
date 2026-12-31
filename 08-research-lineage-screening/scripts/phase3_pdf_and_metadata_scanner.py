#!/usr/bin/env python3
"""
Phase 3: Automated Paper PDF Implementation-Section + PDF Producer Metadata + Prose Arrow-of-Time Scanner.
Zero external dependencies (pure Python stdlib: urllib + zlib + re).
Takes Top 80 Western/Unknown candidates from Phase 2, resolves open-access 1994-2008 PDF URLs
(via OpenAlex works API + stored oa_urls), downloads up to 2 PDFs per candidate (capped at 4MB),
and extracts:
  1. PDF Producer / Creator / Font / MediaBox (Windows/Office/OpenOffice/MiKTeX vs Linux/TeX)
  2. Implementation/Evaluation tokens (C++, MSVC, Win32, Windows XP/NT/2000, OpenSSL, Berkeley DB, Crypto++, prototype)
  3. Raw prose markers (cannot vs can not, e-mail vs email, UK vs US spelling, doubled-word typos)
"""
import csv
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
P2_CSV = f"{BASE}/data/phase2_top160_enriched.csv"
PDF_DIR = f"{BASE}/raw/pdfs"
os.makedirs(PDF_DIR, exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; satoshi-v4-pdf-audit/1.0; mailto:daniel.satoshi.audit@example.org)"}
MAILTO = "daniel.satoshi.audit@example.org"

RE_META_PROD = re.compile(rb"/Producer\s*\(([^)]{1,200})\)")
RE_META_CREA = re.compile(rb"/Creator\s*\(([^)]{1,200})\)")
RE_META_DATE = re.compile(rb"/CreationDate\s*\(([^)]{1,80})\)")
RE_FONT = re.compile(rb"/BaseFont\s*/([A-Za-z0-9_+.-]{2,60})")

RE_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.S)
RE_PDF_STR = re.compile(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)")

IMPL_PATTERNS = {
    "cpp": re.compile(r"\bC\+\+\b", re.I),
    "windows": re.compile(r"\b(Windows\s*(?:XP|2000|NT|98|95|Vista|32)?|Win32|Winsock|MSVC|Visual\s+C\+\+|Visual\s+Studio|MFC|wxWidgets)\b", re.I),
    "openssl_bdb_crypto": re.compile(r"\b(OpenSSL|Berkeley\s*DB|Crypto\+\+|libeay|BIGNUM|ECDSA|secp256k1|SHA-?256|RIPEMD)\b", re.I),
    "proto_impl": re.compile(r"\b(prototype|implemented\s+in|our\s+implementation|simulator|desktop\s+client|benchmark)\b", re.I),
    "alt_stack": re.compile(r"\b(Java|OCaml|Haskell|Python|Linux|FreeBSD|Solaris|Coq|Isabelle)\b", re.I),
}

PROSE_CANNOT = re.compile(r"\bcannot\b", re.I)
PROSE_CAN_NOT = re.compile(r"\bcan\s+not\b", re.I)
PROSE_EMAIL_HYPH = re.compile(r"\be-mail\b", re.I)
PROSE_EMAIL_PLAIN = re.compile(r"\bemail\b", re.I)
PROSE_UK = re.compile(r"\b(colour|behaviour|neighbour|favour|honour|centre|optimise|realise|analyse|catalogue|programme)\b", re.I)
PROSE_US = re.compile(r"\b(color|behavior|neighbor|favor|honor|center|optimize|realize|analyze|catalog)\b", re.I)
PROSE_DOUBLE = re.compile(r"\b(the\s+the|of\s+of|to\s+to|in\s+in|is\s+is|and\s+and|for\s+for)\b", re.I)


def fetch_bytes(url, timeout=15, max_bytes=4_500_000):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        ctype = (resp.headers.get("Content-Type") or "").lower()
        data = resp.read(max_bytes + 1)
        if len(data) > max_bytes:
            return None, "too_large"
        if not data.startswith(b"%PDF") and "pdf" not in ctype:
            return None, f"not_pdf({ctype[:30]})"
        return data, "ok"


def extract_pdf_forensics(data):
    prod = b""
    crea = b""
    cdate = b""
    m = RE_META_PROD.search(data)
    if m:
        prod = m.group(1)
    m = RE_META_CREA.search(data)
    if m:
        crea = m.group(1)
    m = RE_META_DATE.search(data)
    if m:
        cdate = m.group(1)
    fonts = sorted(set(f.decode("latin1", errors="ignore") for f in RE_FONT.findall(data)))[:12]

    # Decompress FlateDecode streams and pull text tokens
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
                s = pm.group(1)
                s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
                parts.append(s.decode("latin1", errors="ignore"))
            if parts:
                chunks.append(" ".join(parts))
        if sum(len(c) for c in chunks) > 180_000:
            break

    full_text = re.sub(r"\s+", " ", " ".join(chunks))
    text_len = len(full_text)

    hits = {}
    for k, pat in IMPL_PATTERNS.items():
        found = sorted(set(x.group(0) for x in pat.finditer(full_text)))
        hits[k] = found[:8]

    n_cannot = len(PROSE_CANNOT.findall(full_text))
    n_can_not = len(PROSE_CAN_NOT.findall(full_text))
    n_em_h = len(PROSE_EMAIL_HYPH.findall(full_text))
    n_em_p = len(PROSE_EMAIL_PLAIN.findall(full_text))
    n_uk = len(PROSE_UK.findall(full_text))
    n_us = len(PROSE_US.findall(full_text))
    n_dbl = len(PROSE_DOUBLE.findall(full_text))

    prod_s = prod.decode("latin1", errors="ignore").strip()
    crea_s = crea.decode("latin1", errors="ignore").strip()
    meta_all = (prod_s + " " + crea_s + " " + " ".join(fonts)).lower()
    win_office_meta = any(k in meta_all for k in ["openoffice", "microsoft", "word", "windows", "miktex", "timesnewroman", "arial", "calibri", "acrobat distiller"])

    return {
        "producer": prod_s[:80],
        "creator": crea_s[:80],
        "creation_date": cdate.decode("latin1", errors="ignore")[:40],
        "fonts_sample": ";".join(fonts[:6]),
        "win_office_meta": win_office_meta,
        "extracted_chars": text_len,
        "impl_cpp": ";".join(hits["cpp"]),
        "impl_windows": ";".join(hits["windows"]),
        "impl_crypto_lib": ";".join(hits["openssl_bdb_crypto"]),
        "impl_proto": ";".join(hits["proto_impl"]),
        "alt_stack": ";".join(hits["alt_stack"]),
        "cannot_vs_can_not": f"{n_cannot}/{n_can_not}",
        "email_hyph_vs_plain": f"{n_em_h}/{n_em_p}",
        "uk_vs_us": f"{n_uk}/{n_us}",
        "doubled_word_typos": n_dbl,
    }


def fetch_author_oa_pdfs(oa_id):
    if not oa_id or not oa_id.startswith("A"):
        return []
    url = f"https://api.openalex.org/works?filter=authorships.author.id:{oa_id},publication_year:1994-2009,open_access.is_oa:true&per-page=8&sort=cited_by_count:desc&select=title,publication_year,open_access,primary_location&mailto={MAILTO}"
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        out = []
        for w in data.get("results", []):
            u = ((w.get("open_access") or {}).get("oa_url")) or ((w.get("primary_location") or {}).get("pdf_url")) or ""
            if u:
                out.append((w.get("publication_year", 0), u, (w.get("title") or "")[:90]))
        return out
    except Exception:
        return []


def scan_one_candidate(r):
    name = r["display_name"]
    cand_urls = []
    for item in (r.get("oa_urls") or "").split("||"):
        item = item.strip()
        if "|" in item:
            yr_s, u = item.split("|", 1)
            if u.startswith("http"):
                cand_urls.append((yr_s.strip(), u.strip(), ""))

    cand_urls.sort(key=lambda x: (
        0 if x[1].lower().endswith(".pdf") else (1 if any(k in x[1].lower() for k in ["eprint.iacr", "arxiv.org", "citeseer", "microsoft", "hpl.hp", "dspace", "usenix", "crypto"]) else 2)
    ))

    best_forensics = None
    pdfs_parsed = 0
    for yr, u, ttl in cand_urls[:4]:
        if pdfs_parsed >= 2:
            break
        if "arxiv.org/abs/" in u:
            u = u.replace("/abs/", "/pdf/") + ".pdf"
        try:
            data, st = fetch_bytes(u, timeout=12)
            if st != "ok" or not data:
                continue
            sha = hashlib.sha256(data).hexdigest()[:12]
            safe_name = re.sub(r"[^a-z0-9_]+", "_", name.lower())[:28]
            fpath = f"{PDF_DIR}/{safe_name}_{yr}_{sha}.pdf"
            if not os.path.exists(fpath):
                open(fpath, "wb").write(data)
            fx = extract_pdf_forensics(data)
            fx["pdf_url"] = u
            fx["pdf_year"] = yr
            fx["pdf_sha12"] = sha
            pdfs_parsed += 1
            if best_forensics is None or fx["extracted_chars"] > best_forensics["extracted_chars"]:
                best_forensics = fx
            elif fx["impl_cpp"] or fx["impl_windows"] or fx["win_office_meta"]:
                for k in ("impl_cpp", "impl_windows", "impl_crypto_lib", "impl_proto"):
                    if fx[k] and not best_forensics[k]:
                        best_forensics[k] = fx[k]
                best_forensics["win_office_meta"] = best_forensics["win_office_meta"] or fx["win_office_meta"]
        except Exception:
            pass

    p3_bonus = 0
    p3_tags = []
    if best_forensics:
        if best_forensics["impl_cpp"]:
            p3_bonus += 8
            p3_tags.append("pdf_cpp")
        if best_forensics["impl_windows"]:
            p3_bonus += 10
            p3_tags.append(f"pdf_win({best_forensics['impl_windows'][:30]})")
        if best_forensics["impl_crypto_lib"]:
            p3_bonus += 6
            p3_tags.append("pdf_crypto_lib")
        if best_forensics["impl_proto"]:
            p3_bonus += 4
            p3_tags.append("pdf_proto")
        if best_forensics["win_office_meta"]:
            p3_bonus += 6
            p3_tags.append("pdf_win_office_meta")
        uk_n, us_n = [int(x) for x in best_forensics["uk_vs_us"].split("/")]
        if uk_n > 0 and us_n > 0:
            p3_bonus += 4
            p3_tags.append("pdf_uk_us_mix")
        elif uk_n > 0:
            p3_bonus += 3
            p3_tags.append("pdf_uk_spell")
        cn_n, c_n = [int(x) for x in best_forensics["cannot_vs_can_not"].split("/")]
        if cn_n >= 2 and c_n == 0:
            p3_bonus += 3
            p3_tags.append("pdf_100pct_cannot")
        elif c_n >= 2 and cn_n == 0:
            p3_bonus -= 4
            p3_tags.append("pdf_can_not_split")
        if best_forensics["doubled_word_typos"] >= 2:
            p3_bonus -= 4
            p3_tags.append(f"pdf_dbl_typos({best_forensics['doubled_word_typos']})")
    else:
        p3_tags.append("no_oa_pdf(0_penalty)")

    p3_total = int(r["v4_score"]) + p3_bonus
    return {
        "p3_total_score": p3_total,
        "v4_p2_score": int(r["v4_score"]),
        "p3_pdf_bonus": p3_bonus,
        "display_name": name,
        "in_07_pool": r["in_07_pool"],
        "region": r["region"],
        "countries": r["countries"],
        "earliest_year": r["earliest_year"],
        "latest_year": r["latest_year"],
        "w_02_06": r["w_02_06"],
        "w_07_10": r["w_07_10"],
        "w_11_15": r["w_11_15"],
        "lull_index": r["lull_index"],
        "institutions": r["institutions"],
        "pdfs_parsed": pdfs_parsed,
        "producer": best_forensics["producer"] if best_forensics else "",
        "creator": best_forensics["creator"] if best_forensics else "",
        "win_office_meta": str(best_forensics["win_office_meta"]) if best_forensics else "",
        "extracted_chars": best_forensics["extracted_chars"] if best_forensics else 0,
        "impl_cpp": best_forensics["impl_cpp"] if best_forensics else "",
        "impl_windows": best_forensics["impl_windows"] if best_forensics else "",
        "impl_crypto_lib": best_forensics["impl_crypto_lib"] if best_forensics else "",
        "cannot_vs_can_not": best_forensics["cannot_vs_can_not"] if best_forensics else "",
        "uk_vs_us": best_forensics["uk_vs_us"] if best_forensics else "",
        "doubled_word_typos": best_forensics["doubled_word_typos"] if best_forensics else "",
        "pdf_url": best_forensics["pdf_url"] if best_forensics else "",
        "p3_tags": ";".join(p3_tags),
        "v4_notes": r["v4_notes"],
        "sample_titles": r["sample_titles"],
    }


def main():
    rows = [
        r for r in csv.DictReader(open(P2_CSV, encoding="utf-8"))
        if r["region"] != "NON_WEST"
    ]
    targets = rows[:70]
    print(f"Phase 3 PDF & Metadata Forensics on Top {len(targets)} Western/Unknown Phase 2 candidates (6 threads)...", flush=True)

    out_rows = []
    pdf_ok_total = 0
    done_cnt = 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [ex.submit(scan_one_candidate, r) for r in targets]
        for fut in as_completed(futs):
            rec = fut.result()
            out_rows.append(rec)
            pdf_ok_total += rec["pdfs_parsed"]
            done_cnt += 1
            if done_cnt % 15 == 0 or done_cnt == len(targets):
                print(f"  Scanned {done_cnt}/{len(targets)} candidates (PDFs parsed so far: {pdf_ok_total})...", flush=True)

    out_rows.sort(key=lambda x: (x["p3_total_score"], x["p3_pdf_bonus"]), reverse=True)
    out_csv = f"{BASE}/data/phase3_pdf_forensics.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    summary = {
        "candidates_scanned": len(out_rows),
        "candidates_with_parsed_pdf": sum(1 for x in out_rows if x["pdfs_parsed"] > 0),
        "total_pdfs_parsed": pdf_ok_total,
        "pdf_cpp_hits": sum(1 for x in out_rows if x["impl_cpp"]),
        "pdf_windows_hits": sum(1 for x in out_rows if x["impl_windows"]),
        "pdf_win_office_meta_hits": sum(1 for x in out_rows if x["win_office_meta"] == "True"),
        "top_35": out_rows[:35],
    }
    with open(f"{BASE}/data/phase3_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n=== PHASE 3 PDF FORENSICS COMPLETE ===")
    print(f"Candidates={len(out_rows)} | With PDF={summary['candidates_with_parsed_pdf']} | PDFs={pdf_ok_total} | C++={summary['pdf_cpp_hits']} | Win={summary['pdf_windows_hits']} | Win/Office Meta={summary['pdf_win_office_meta_hits']}")
    for i, x in enumerate(out_rows[:30], 1):
        nt = "NEW" if x["in_07_pool"] == "False" else "07 "
        print(f"  #{i:2d} [{x['p3_total_score']:3d} = {x['v4_p2_score']}+{x['p3_pdf_bonus']:+d}] [{nt}] {x['display_name']} ({x['countries'] or x['region']}) | 02-06:{x['w_02_06']} 07-10:{x['w_07_10']} | pdf={x['pdfs_parsed']} [{x['p3_tags'][:45]}] | {x['institutions'][:42]}")


if __name__ == "__main__":
    main()
