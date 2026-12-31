#!/usr/bin/env python3
"""
Phase 4 Clean TJ-Aware Primary PDF Prose & Implementation Audit (Zero Homonyms).
Re-parses verified primary PDFs with proper TJ kerning reconstruction + fetches verified
CS/Crypto primary PDFs for Ilya Mironov, Kevin Lai (Tycoon), John R. Douceur (Sybil/Lottery Trees),
David Soldera (Tate Pairing), David Jao (Elliptic Curves), Nick Howgrave-Graham (LLL),
Yair Frankel (Fair Off-Line E-Cash / Escrow), and John Malone-Lee (if mirror available).
"""
import hashlib
import json
import os
import re
import urllib.request
import zlib

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
PDF_DIR = f"{BASE}/raw/phase4_verified_pdfs"
os.makedirs(PDF_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

VERIFIED_DOCS = [
    # (candidate, solo, year, title, url)
    ("John R. Douceur", True, 2002, "The Sybil Attack (IPTPS 2002, MSR)", "https://www.microsoft.com/en-us/research/wp-content/uploads/2002/01/IPTPS2002.pdf"),
    ("John R. Douceur", False, 2007, "Lottery Trees: Motivational Deployment of Networked Systems (SIGCOMM 2007)", "https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/sigcomm2007.pdf"),
    ("David Soldera", False, 2002, "Implementing the Tate Pairing (ANTS 2002 / arXiv cs/0202010)", "https://arxiv.org/pdf/cs/0202010.pdf"),
    ("David Jao", False, 2004, "Do All Elliptic Curves of the Same Order Have the Same Difficulty of Discrete Log? (arXiv math/0411378)", "https://arxiv.org/pdf/math/0411378.pdf"),
    ("David Jao", False, 2010, "Constructing elliptic curve isogenies in quantum subexponential time (arXiv 1012.4019)", "https://arxiv.org/pdf/1012.4019.pdf"),
    ("Nick Howgrave-Graham", False, 2010, "Variants of the LLL Algorithm in Digital Communications (arXiv 1006.1661)", "https://arxiv.org/pdf/1006.1661.pdf"),
    ("Kevin Lai", False, 2004, "Tycoon: A Distributed Market-based Resource Allocation System (arXiv cs/0404013)", "https://arxiv.org/pdf/cs/0404013.pdf"),
    ("Kevin Lai", False, 2004, "Tycoon: An Implementation of a Distributed, Market-Based Resource Allocation System (arXiv cs/0412038)", "https://arxiv.org/pdf/cs/0412038.pdf"),
    ("Yair Frankel", False, 1995, "Escrow Encryption Systems Visited (CRYPTO 1995 Springer PDF)", "https://link.springer.com/content/pdf/10.1007/3-540-44750-4_18.pdf"),
    ("Yair Frankel", False, 1995, "Fair Off-Line E-Cash / Springer CRYPTO 1995", "https://link.springer.com/content/pdf/10.1007/3-540-44750-4_23.pdf"),
    ("Ilya Mironov", True, 2002, "(Not So) Random Shuffles of RC4 (Stanford/CRYPTO 2002)", "https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/rc4.pdf"),
    ("Ilya Mironov", True, 2005, "Hash Functions: Theory, Attacks, and Applications (MSR TR 2005)", "https://www.microsoft.com/en-us/research/wp-content/uploads/2005/01/tr-2005-187.pdf"),
    ("John Malone-Lee", False, 2010, "Wildcarded Identity-Based Encryption (HAL / JoC)", "https://hal.science/hal-00509299/document"),
]

RE_META_PROD = re.compile(rb"/Producer\s*\(([^)]{1,200})\)")
RE_META_CREA = re.compile(rb"/Creator\s*\(([^)]{1,200})\)")
RE_META_DATE = re.compile(rb"/CreationDate\s*\(([^)]{1,80})\)")
RE_FONT = re.compile(rb"/BaseFont\s*/([A-Za-z0-9_+.-]{2,60})")
RE_STREAM = re.compile(rb"stream\r?\n(.*?)\r?\nendstream", re.S)
RE_TJ_ARRAY = re.compile(rb"\[(.*?)\]\s*TJ", re.S)
RE_TJ_TOKEN = re.compile(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)|(-?\d+(?:\.\d+)?)")
RE_TJ_SINGLE = re.compile(rb"\(([^()\\]*(?:\\.[^()\\]*)*)\)\s*Tj")

RE_CANNOT = re.compile(r"\bcannot\b", re.I)
RE_CAN_NOT = re.compile(r"\bcan\s+not\b", re.I)
RE_EMAIL_H = re.compile(r"\be-mail\b", re.I)
RE_EMAIL_P = re.compile(r"\bemail\b", re.I)
RE_UK = re.compile(r"\b(colour|behaviour|neighbour|favour|honour|centre|optimise|optimised|realise|analyse|analysed|catalogue|programme|modelling|labelled|minimise|generalise|standardise|initialise|characterise)\b", re.I)
RE_US = re.compile(r"\b(color|behavior|neighbor|favor|honor|center|optimize|optimized|realize|analyze|analyzed|catalog|modeling|labeled|minimize|generalize|standardize|initialize|characterize)\b", re.I)
RE_DBL = re.compile(r"\b(the\s+the|of\s+of|to\s+to|in\s+in|is\s+is|and\s+and|for\s+for|that\s+that|we\s+we)\b", re.I)
RE_IMPL = {
    "cpp": re.compile(r"\bC\+\+\b|\bVisual\s+C\b|\bMSVC\b", re.I),
    "windows": re.compile(r"\b(Windows\s*(?:XP|2000|NT|98|95|Vista|32)?|Win32|Winsock|MSVC|Visual\s+Studio)\b", re.I),
    "crypto_lib": re.compile(r"\b(OpenSSL|Berkeley\s*DB|Crypto\+\+|MIRACL|NTL|GMP|ECDSA|secp256k1|SHA-?256|RIPEMD)\b", re.I),
    "alt_stack": re.compile(r"\b(Java|OCaml|Haskell|Python|Linux|FreeBSD|Solaris|Magma|PARI|C#|\.NET)\b", re.I),
}


def decode_pdf_str(b):
    b = b.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
    return b.decode("latin1", errors="ignore")


def extract_clean_text(data):
    out_parts = []
    for sm in RE_STREAM.finditer(data):
        raw = sm.group(1)
        try:
            s = zlib.decompress(raw)
        except Exception:
            if b"Tj" in raw or b"TJ" in raw:
                s = raw
            else:
                continue
        if b"TJ" in s:
            for m in RE_TJ_ARRAY.finditer(s):
                buf = []
                for tm in RE_TJ_TOKEN.finditer(m.group(1)):
                    if tm.group(1) is not None:
                        buf.append(decode_pdf_str(tm.group(1)))
                    elif tm.group(2) is not None:
                        try:
                            val = float(tm.group(2))
                            if val < -120:
                                buf.append(" ")
                        except Exception:
                            pass
                if buf:
                    out_parts.append("".join(buf))
        if b"Tj" in s:
            for m in RE_TJ_SINGLE.finditer(s):
                out_parts.append(decode_pdf_str(m.group(1)))
        if sum(len(x) for x in out_parts) > 300_000:
            break
    txt = " ".join(out_parts)
    # Collapse broken single-space ligature artifacts lightly
    txt = re.sub(r"\s+", " ", txt)
    return txt


def main():
    report = []
    for cand, solo, yr, title, url in VERIFIED_DOCS:
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=18) as resp:
                data = resp.read(7_000_000)
            if not data.startswith(b"%PDF"):
                print(f"[SKIP-NOTPDF] {cand} | {title}")
                continue
            sha = hashlib.sha256(data).hexdigest()
            safe = re.sub(r"[^a-z0-9]+", "_", cand.lower()).strip("_")
            fpath = f"{PDF_DIR}/{safe}_{yr}_{sha[:8]}.pdf"
            open(fpath, "wb").write(data)

            prod = (RE_META_PROD.search(data).group(1).decode("latin1", errors="ignore").strip() if RE_META_PROD.search(data) else "")
            crea = (RE_META_CREA.search(data).group(1).decode("latin1", errors="ignore").strip() if RE_META_CREA.search(data) else "")
            fonts = sorted(set(f.decode("latin1", errors="ignore") for f in RE_FONT.findall(data)))[:8]
            txt = extract_clean_text(data)

            n_cannot = len(RE_CANNOT.findall(txt))
            n_can_not = len(RE_CAN_NOT.findall(txt))
            n_em_h = len(RE_EMAIL_H.findall(txt))
            n_em_p = len(RE_EMAIL_P.findall(txt))
            uk = [x.group(0).lower() for x in RE_UK.finditer(txt)]
            us = [x.group(0).lower() for x in RE_US.finditer(txt)]
            dbl = [x.group(0).lower() for x in RE_DBL.finditer(txt)]
            impl = {k: sorted(set(x.group(0) for x in p.finditer(txt)))[:8] for k, p in RE_IMPL.items()}

            rec = {
                "candidate": cand,
                "solo": solo,
                "year": yr,
                "title": title,
                "url": url,
                "sha256": sha,
                "producer": prod[:90],
                "creator": crea[:90],
                "fonts": ";".join(fonts[:6]),
                "extracted_chars": len(txt),
                "cannot": n_cannot,
                "can_not": n_can_not,
                "email_hyph_vs_plain": f"{n_em_h}/{n_em_p}",
                "uk_count": len(uk),
                "uk_words": sorted(set(uk))[:8],
                "us_count": len(us),
                "us_words": sorted(set(us))[:8],
                "doubled_words": len(dbl),
                "doubled_sample": dbl[:5],
                "impl_cpp": impl["cpp"],
                "impl_windows": impl["windows"],
                "impl_crypto_lib": impl["crypto_lib"],
                "alt_stack": impl["alt_stack"],
            }
            report.append(rec)
            print(f"[OK] {cand:20s} ({yr}, solo={str(solo):5s}) | chars={len(txt):6d} | cannot/can_not={n_cannot}/{n_can_not} | uk/us={len(uk)}/{len(us)} | dbl={len(dbl)} | cpp={impl['cpp']} win={impl['windows']} alt={impl['alt_stack'][:3]} | prod={prod[:36]}")
        except Exception as e:
            print(f"[SKIP] {cand:20s} ({yr}) {type(e).__name__}: {url}")

    out_path = f"{BASE}/data/phase4_verified_primary_pdf_audit.json"
    with open(out_path, "w") as f:
        json.dump(report, f, indent=2)
    print(f"\nSaved {len(report)} verified primary PDF audits to {out_path}")


if __name__ == "__main__":
    main()
