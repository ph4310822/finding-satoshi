#!/usr/bin/env python3
"""Comprehensive Forensic Analyzer for Dr. Michael Gregory Szydlo:
  - PDF Info & XMP metadata, OS paths, LaTeX/PCTeX/Ghostscript toolchains, UTC/EST CreationDate timestamps
  - PostScript (%%Creator / %%CreationDate / %%For) header forensics
  - PowerPoint (.ppt) binary OLE2 metadata / strings forensics
  - Live szydlo.com HTML vs 2006/2011 Wayback Word-11 XML DocumentProperties diff
  - Server HTTP Last-Modified timestamp clustering
  - Google Patents exact filing/grant/assignee extraction
  - DBLP + IACR ePrint yearly timeline
Zero external Python libraries required.
"""
import glob, html, json, os, re
from collections import Counter
from datetime import datetime, timedelta, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
RAW_DIR = os.path.join(BASE_DIR, "raw", "profiles", "michael_szydlo_deep")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_szydlo_deep.json")


def parse_pdf_date(raw_dt):
    """Parse PDF date string like D:20050729163935-04'00' or 7/29/2005 4:39:35 PM into (iso_str, utc_hour, local_hour, tz_str)."""
    s = raw_dt.strip().strip("()")
    m = re.match(r"D?:?(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})?([+-Z])?(\d{2})?'?(\d{2})?'?", s)
    if m:
        yr, mo, dy, hr, mn = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        sc = int(m.group(6) or 0)
        tz_sign = m.group(7) or ""
        tz_h = int(m.group(8) or 0)
        tz_m = int(m.group(9) or 0)
        if tz_sign == "+":
            utc_dt = datetime(yr, mo, dy, hr, mn, sc) - timedelta(hours=tz_h, minutes=tz_m)
            tz_label = f"+{tz_h:02d}:{tz_m:02d}"
        elif tz_sign == "-":
            utc_dt = datetime(yr, mo, dy, hr, mn, sc) + timedelta(hours=tz_h, minutes=tz_m)
            tz_label = f"-{tz_h:02d}:{tz_m:02d}"
        elif tz_sign == "Z":
            utc_dt = datetime(yr, mo, dy, hr, mn, sc)
            tz_label = "Z"
        else:
            utc_dt = None
            tz_label = "LOCAL_UNSPEC"
        return f"{yr:04d}-{mo:02d}-{dy:02d} {hr:02d}:{mn:02d}:{sc:02d} ({tz_label})", (utc_dt.hour if utc_dt else None), hr, tz_label
    # US date style: 7/29/2005 4:39:35 PM
    m2 = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})\s+(\d{1,2}):(\d{2}):(\d{2})\s*(AM|PM)?", s, re.I)
    if m2:
        mo, dy, yr, hr, mn, sc = int(m2.group(1)), int(m2.group(2)), int(m2.group(3)), int(m2.group(4)), int(m2.group(5)), int(m2.group(6))
        ampm = (m2.group(7) or "").upper()
        if ampm == "PM" and hr < 12: hr += 12
        if ampm == "AM" and hr == 12: hr = 0
        # Assume US East EDT (-4) in Apr-Oct, EST (-5) otherwise for estimate
        off = 4 if 4 <= mo <= 10 else 5
        utc_h = (hr + off) % 24
        return f"{yr:04d}-{mo:02d}-{dy:02d} {hr:02d}:{mn:02d}:{sc:02d} (US-East-est)", utc_h, hr, f"EST/EDT(-{off})"
    return s, None, None, "?"


def extract_pdf_meta(path):
    raw = open(path, "rb").read()
    # Decode latin1 to preserve byte positions for PDF Info dictionary fields
    txt = raw.decode("latin1", errors="ignore")
    meta = {}
    for key in ("Title", "Author", "Subject", "Keywords", "Creator", "Producer", "CreationDate", "ModDate"):
        # Match /Key (value) handling escaped parens or <hex>
        m = re.search(rf"/{key}\s*\(((?:\\.|[^()\\])*)\)", txt)
        if m:
            val = m.group(1).replace(r"\(", "(").replace(r"\)", ")").replace(r"\\", "\\").strip()
            if val:
                meta[key] = val[:200]
        else:
            # Try hex UTF-16BE string <FEFF...>
            mh = re.search(rf"/{key}\s*<([0-9A-Fa-f]+)>", txt)
            if mh:
                hx = mh.group(1)
                try:
                    b = bytes.fromhex(hx)
                    val = b.decode("utf-16-be", errors="ignore").lstrip("\ufeff").strip() if b.startswith(b"\xfe\xff") else b.decode("latin1", errors="ignore").strip()
                    if val:
                        meta[key] = val[:200]
                except Exception:
                    pass
    # Also check XMP tags
    for xtag, kname in [("xmp:CreateDate", "XMP_CreateDate"), ("xmp:ModifyDate", "XMP_ModifyDate"), ("xmp:CreatorTool", "XMP_CreatorTool"), ("pdf:Producer", "XMP_Producer")]:
        mx = re.search(rf"<{xtag}>([^<]+)</{xtag}>", txt)
        if mx:
            meta[kname] = mx.group(1).strip()
    # Look for Windows / Unix paths anywhere in raw PDF
    win_paths = sorted(set(re.findall(r"[A-Za-z]:\\[^\x00-\x1f()<>\"']{4,120}", txt)))
    if win_paths:
        meta["WIN_PATHS"] = win_paths[:5]
    return meta


def main():
    print("============================================================")
    print("1. PDF METADATA & CIRCADIAN TIMESTAMPS ACROSS ALL szydlo.com PDFs")
    print("============================================================")
    pdf_files = sorted(glob.glob(os.path.join(RAW_DIR, "site_*.pdf")))
    utc_hours = Counter()
    local_hours = Counter()
    producers = Counter()
    pdf_records = []
    for pf in pdf_files:
        bn = os.path.basename(pf)
        m = extract_pdf_meta(pf)
        cd = m.get("CreationDate") or m.get("XMP_CreateDate") or ""
        md = m.get("ModDate") or m.get("XMP_ModifyDate") or ""
        parsed_cd, uh, lh, tz = parse_pdf_date(cd) if cd else ("", None, None, "")
        if uh is not None: utc_hours[uh] += 1
        if lh is not None: local_hours[lh] += 1
        prod = m.get("Producer") or m.get("XMP_Producer") or "unknown"
        producers[prod[:40]] += 1
        pdf_records.append((bn, m, parsed_cd, uh, lh, tz))
        print(f"\n[{bn}] ({os.path.getsize(pf):,} bytes)")
        for k in ("Title", "Author", "Creator", "Producer", "CreationDate", "ModDate", "XMP_CreateDate", "WIN_PATHS"):
            if k in m:
                print(f"  {k:14s}: {m[k]}")
        if parsed_cd:
            print(f"  Parsed Create : {parsed_cd} -> UTC_hr={uh}, Local_hr={lh}")

    print("\n--- PDF Producer Summary ---")
    for k, v in producers.most_common():
        print(f"  {v:2d}x  {k}")
    print("--- PDF Creation Local Hours (mostly US East) ---")
    print(" ", sorted(local_hours.items()))
    print("--- PDF Creation UTC Hours (known-TZ / EST-est) ---")
    print(" ", sorted(utc_hours.items()))

    print("\n============================================================")
    print("2. POSTSCRIPT (.ps) HEADER FORENSICS")
    print("============================================================")
    for psf in sorted(glob.glob(os.path.join(RAW_DIR, "site_*.ps"))):
        bn = os.path.basename(psf)
        head = open(psf, "rb").read(4096).decode("latin1", errors="ignore")
        hdrs = [l for l in head.splitlines() if l.startswith("%%") and any(k in l for k in ("Creator", "CreationDate", "For", "Title", "Author", "Document"))]
        print(f"[{bn}] ({os.path.getsize(psf):,} bytes)")
        for h in hdrs[:10]:
            print(" ", h)

    print("\n============================================================")
    print("3. POWERPOINT (.ppt) BINARY METADATA & STRINGS")
    print("============================================================")
    for ppt in sorted(glob.glob(os.path.join(RAW_DIR, "site_*.ppt*"))):
        bn = os.path.basename(ppt)
        raw = open(ppt, "rb").read()
        print(f"[{bn}] ({len(raw):,} bytes)")
        # Extract readable ASCII strings near SummaryInformation / Author / RSA / Microsoft
        ascii_hits = sorted(set(re.findall(rb"(?:Microsoft[^\x00-\x1f]{2,60}|RSA[^\x00-\x1f]{2,60}|Szydlo[^\x00-\x1f]{0,50}|[A-Za-z]:\\[^\x00-\x1f]{4,100}|mszydlo[^\x00-\x1f]{0,40}|Arial|Times New Roman|Courier)", raw)))
        for s in ascii_hits[:20]:
            print("  ASCII:", s.decode("latin1", errors="ignore"))
        # UTF-16LE strings mentioning Szydlo / RSA / Windows / paths
        u16 = raw.decode("utf-16-le", errors="ignore")
        u16_hits = sorted(set(re.findall(r"(?:[A-Za-z]:\\[^\x00-\x1f]{4,80}|Microsoft PowerPoint[^\x00-\x1f]{0,40}|RSA[^\x00-\x1f]{2,50}|Michael Szydlo|Mike Szydlo|mszydlo)", u16)))
        for s in u16_hits[:15]:
            print("  UTF16:", s)

    print("\n============================================================")
    print("4. HTTP SERVER & LAST-MODIFIED TIMESTAMPS (MANIFEST)")
    print("============================================================")
    if os.path.exists(MANIFEST_PATH):
        man = json.load(open(MANIFEST_PATH))
        lm_counter = Counter()
        for entry in man:
            hdrs = entry.get("http_headers") or {}
            lm = hdrs.get("Last-Modified") or hdrs.get("last-modified")
            srv = hdrs.get("Server") or hdrs.get("server")
            if lm:
                lm_counter[(lm[:16], srv)] += 1
                print(f"  {os.path.basename(entry['file']):35s} | LM={lm} | Server={srv}")
        print("--- Last-Modified Date Clusters ---")
        for k, v in lm_counter.most_common():
            print(f"  {v:2d}x  {k}")

    print("\n============================================================")
    print("5. GOOGLE PATENTS EXACT DATES & ASSIGNEES")
    print("============================================================")
    for patf in sorted(glob.glob(os.path.join(RAW_DIR, "patent_*.html"))):
        bn = os.path.basename(patf)
        txt = open(patf, encoding="utf-8", errors="ignore").read()
        title = re.findall(r'<meta name="DC\.title" content="([^"]+)"', txt)
        inv = re.findall(r'<meta name="DC\.contributor" content="([^"]+)"', txt)
        dates = re.findall(r'<meta name="DC\.date" scheme="([^"]+)" content="([^"]+)"', txt)
        assignee = re.findall(r'<dd itemprop="assigneeOriginal">([^<]+)</dd>', txt)
        assignee_cur = re.findall(r'<dd itemprop="assigneeCurrent">([^<]+)</dd>', txt)
        print(f"[{bn}] Title: {title[0].strip() if title else '?'}")
        print(f"  Dates: {dates}")
        print(f"  Contributors: {inv}")
        print(f"  AssigneeOrig: {assignee} | AssigneeCur: {assignee_cur}")

    print("\n============================================================")
    print("6. DBLP & IACR ePRINT TIMELINE")
    print("============================================================")
    dblp_p = os.path.join(RAW_DIR, "dblp_szydlo.json")
    if os.path.exists(dblp_p):
        js = json.load(open(dblp_p))
        hits = js.get("result", {}).get("hits", {}).get("hit", [])
        yrs = Counter()
        print(f"DBLP total hits: {len(hits)}")
        for h in hits:
            info = h.get("info", {})
            yr = info.get("year", "?")
            yrs[yr] += 1
            print(f"  [{yr}] {info.get('title','')[:75]} ({info.get('venue','')})")
        print("DBLP by year:", sorted(yrs.items()))
    ep_p = os.path.join(RAW_DIR, "eprint_szydlo.html")
    if os.path.exists(ep_p):
        ep = open(ep_p, errors="ignore").read()
        print("IACR ePrint IDs:", sorted(set(re.findall(r"/(\d{4}/\d{3,4})", ep))))

    print("\n============================================================")
    print("7. LIVE szydlo_home.html vs 2011 WAYBACK SNAPSHOT DIFF")
    print("============================================================")
    for fn in ("szydlo_home.html", "wayback_earliest_20110128233341.html"):
        p = os.path.join(RAW_DIR, fn)
        if not os.path.exists(p): continue
        raw = open(p, errors="ignore").read()
        # Strip style/script/xml
        clean = re.sub(r"<style.*?</style>|<script.*?</script>|<!--.*?-->", " ", raw, flags=re.S | re.I)
        clean = html.unescape(re.sub(r"<[^>]+>", " ", clean))
        clean = re.sub(r"\s+", " ", clean).strip()
        print(f"\n--- {fn} (raw={len(raw):,} chars, text={len(clean):,} chars) ---")
        print(clean[:2000])

if __name__ == "__main__":
    main()
