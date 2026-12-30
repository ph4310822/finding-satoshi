#!/usr/bin/env python3
"""Deep OSINT & Forensic Harvest for Dr. Michael Gregory Szydlo:
  1. Domain & Infrastructure: Verisign RDAP, Google DoH DNS (A/AAAA/MX/TXT/NS/SOA), ARIN IP RDAP, crt.sh CT logs
  2. Wayback Machine CDX history for szydlo.com/* + historical snapshots (earliest, ~2007-2008, ~2010-2011)
  3. Full crawl of live http://www.szydlo.com/ (all HTML pages, PDFs, PPTs, Resume) + exact HTTP Last-Modified headers
  4. DBLP JSON + IACR ePrint + Google Patents (US8156029B2, US7219368B2, US8346742B2, US8605590B2)
Strictly public sanctioned endpoints; no auth/CAPTCHA bypass.
"""
import hashlib, json, os, re, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "michael_szydlo_deep")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_szydlo_deep.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicForensicAudit/1.0 (mailto:audit@example.org)"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("rdap.verisign.com", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=30, delay=0.5, save_headers=False):
    out_path = os.path.join(OUT_DIR, fname)
    ts = datetime.now(timezone.utc).isoformat()
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status = resp.getcode()
            hdrs = dict(resp.headers.items())
            data = resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            entry = {
                "file": f"profiles/michael_szydlo_deep/{fname}",
                "url": url,
                "status": status,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "fetched_utc": ts,
            }
            if save_headers:
                entry["http_headers"] = {
                    k: v for k, v in hdrs.items()
                    if k.lower() in ("server", "last-modified", "etag", "content-type", "content-length", "date", "x-powered-by", "via")
                }
            manifest.append(entry)
            lm = hdrs.get("Last-Modified") or hdrs.get("last-modified") or ""
            print(f"  [OK {status}] {fname} ({len(data):,} bytes) {('LM=' + lm) if lm else ''}")
            time.sleep(delay)
            return data, hdrs
    except Exception as e:
        manifest.append({
            "file": f"profiles/michael_szydlo_deep/{fname}",
            "url": url,
            "status": f"ERROR: {e}",
            "bytes": 0,
            "sha256": None,
            "fetched_utc": ts,
        })
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)
        return None, {}

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []

    print("=== 1. Domain & DNS Forensics (szydlo.com) ===")
    fetch("rdap_szydlo_com.json", "https://rdap.verisign.com/com/v1/domain/szydlo.com", manifest)
    for rtype in ("A", "AAAA", "MX", "TXT", "NS", "SOA"):
        fetch(f"dns_szydlo_{rtype}.json", f"https://dns.google/resolve?name=szydlo.com&type={rtype}", manifest, delay=0.25)
    fetch("dns_www_szydlo_A.json", "https://dns.google/resolve?name=www.szydlo.com&type=A", manifest, delay=0.25)
    fetch("dns_mail_szydlo_A.json", "https://dns.google/resolve?name=mail.szydlo.com&type=A", manifest, delay=0.25)

    # Resolve IP hosting provider via ARIN RDAP
    a_path = os.path.join(OUT_DIR, "dns_szydlo_A.json")
    if os.path.exists(a_path):
        try:
            a_js = json.load(open(a_path))
            ips = [ans["data"] for ans in a_js.get("Answer", []) if ans.get("type") == 1]
            for ip in ips[:2]:
                fetch(f"arin_ip_{ip.replace('.', '_')}.json", f"https://rdap.arin.net/registry/ip/{ip}", manifest, delay=0.3)
        except Exception:
            pass

    fetch("crtsh_szydlo.json", "https://crt.sh/?q=%25.szydlo.com&output=json", manifest, timeout=45)

    print("=== 2. Wayback Machine CDX History for szydlo.com ===")
    cdx_data, _ = fetch(
        "wayback_cdx_szydlo.json",
        "https://web.archive.org/cdx/search/cdx?url=szydlo.com/*&output=json&fl=timestamp,original,statuscode,mimetype,digest,length&limit=500",
        manifest,
        timeout=45,
    )
    if cdx_data:
        try:
            rows = json.loads(cdx_data)
            if len(rows) > 1:
                hdr, recs = rows[0], rows[1:]
                # Pick root index snapshots: earliest, ~2007-2008, ~2010-2011, ~2016
                root_recs = [r for r in recs if re.match(r"^https?://(www\.)?szydlo\.com/?(index\.html?)?$", r[1], re.I) and r[2] == "200"]
                picks = {}
                if root_recs:
                    picks["earliest"] = root_recs[0]
                    for r in root_recs:
                        yr = int(r[0][:4])
                        if yr in (2004, 2005, 2006) and "mid2000s" not in picks:
                            picks["mid2000s"] = r
                        if yr in (2007, 2008) and "y2007_2008" not in picks:
                            picks["y2007_2008"] = r
                        if yr in (2009, 2010, 2011) and "y2009_2011" not in picks:
                            picks["y2009_2011"] = r
                        if yr >= 2015 and "later" not in picks:
                            picks["later"] = r
                for tag, r in picks.items():
                    wb_url = f"https://web.archive.org/web/{r[0]}id_/{r[1]}"
                    fetch(f"wayback_{tag}_{r[0]}.html", wb_url, manifest, timeout=45, delay=1.0)
        except Exception as e:
            print(f"  [WARN] Wayback parse error: {e}")

    print("=== 3. Live szydlo.com Full Site & Document Harvest (with Last-Modified headers) ===")
    home_data, _ = fetch("szydlo_home.html", "http://www.szydlo.com/", manifest, save_headers=True)
    if home_data:
        html_txt = home_data.decode("utf-8", errors="ignore")
        hrefs = sorted(set(re.findall(r'href\s*=\s*["\']([^"\']+)["\']', html_txt, re.I)))
        print(f"  Found {len(hrefs)} links on szydlo.com homepage.")
        for href in hrefs:
            if href.startswith(("mailto:", "javascript:", "#")):
                continue
            full_url = urllib.parse.urljoin("http://www.szydlo.com/", href)
            parsed = urllib.parse.urlparse(full_url)
            if "szydlo.com" not in parsed.netloc.lower():
                continue
            base = os.path.basename(parsed.path.rstrip("/")) or "index.html"
            safe_fn = "site_" + re.sub(r"[^a-zA-Z0-9._-]", "_", base)
            if safe_fn.endswith((".pdf", ".ppt", ".pptx", ".ps", ".html", ".htm", ".txt", ".doc", ".docx", ".jpg", ".png", ".gif")):
                fetch(safe_fn, full_url, manifest, timeout=45, delay=0.4, save_headers=True)

    print("=== 4. DBLP, IACR ePrint & Google Patents ===")
    fetch("dblp_szydlo.json", "https://dblp.org/search/publ/api?q=Michael+Szydlo&h=100&format=json", manifest)
    fetch("eprint_szydlo.html", "https://eprint.iacr.org/search?q=Szydlo", manifest)
    for pat in ("US8156029B2", "US7219368B2", "US6970070B2", "US8346742B2", "US8605590B2"):
        fetch(f"patent_{pat}.html", f"https://patents.google.com/patent/{pat}/en", manifest, delay=0.8)

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Szydlo deep forensic harvest complete ({len(manifest)} snapshots logged).")

if __name__ == "__main__":
    main()
