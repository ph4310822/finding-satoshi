#!/usr/bin/env python3
"""Primary-source forensic fetcher for all 10 Tier A net-new candidates (Stage 4 + Phase 2)."""
import hashlib, json, os, socket, ssl, sys, time, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "tier_a")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_tier_a.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("api.crossref.org", 443)
        return True
    except OSError:
        return False

def fetch(fname, url, manifest, timeout=30, delay=0.3):
    out_path = os.path.join(OUT_DIR, fname)
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX if url.startswith("https") else None) as resp:
            status, data = resp.getcode(), resp.read()
            with open(out_path, "wb") as f:
                f.write(data)
            manifest.append({
                "file": f"tier_a/{fname}",
                "url": url,
                "status": status,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
                "fetched_utc": ts,
            })
            print(f"  [OK {status}] {fname} ({len(data):,} bytes)")
            time.sleep(delay)
    except Exception as e:
        manifest.append({
            "file": f"tier_a/{fname}",
            "url": url,
            "status": f"ERROR: {e}",
            "bytes": 0,
            "sha256": None,
            "fetched_utc": ts,
        })
        print(f"  [FAIL] {fname}: {e}")
        time.sleep(delay)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    targets = [
        # 1. Jeffrey Robert Burstein (MIT 1998 MicroMint)
        ("burstein_dspace.html", "https://dspace.mit.edu/handle/1721.1/46203"),
        ("burstein_eprint.html", "https://eprint.iacr.org/search?q=Jeffrey+Burstein"),
        # 2. Michael J. Wiener (Waterloo / Entrust / Irdeto / Michael James on Money)
        ("wiener_blog.html", "https://www.michaeljamesonmoney.com/"),
        ("wiener_eprint.html", "https://eprint.iacr.org/search?q=Michael+Wiener"),
        ("wiener_crossref.json", "https://api.crossref.org/works?query.author=Michael+J.+Wiener&rows=25"),
        # 3. Dr. Stuart G. Stubblebine (Stubblebine Research Labs)
        ("stubblebine_eprint.html", "https://eprint.iacr.org/search?q=Stuart+Stubblebine"),
        ("stubblebine_crossref.json", "https://api.crossref.org/works?query.author=Stuart+Stubblebine&rows=30"),
        # 4. Tim Deegan (Cambridge PhD 2006 -> XenSource / Citrix)
        ("deegan_home.html", "https://www.phlegethon.org/~tjd/"),
        ("deegan_xen_commits_2009.json", "https://api.github.com/repos/xen-project/xen/commits?author=Tim+Deegan&since=2008-10-01T00:00:00Z&until=2011-05-01T00:00:00Z&per_page=100"),
        # 5. Robert P. Gallant & 6. Robert J. Lambert (Certicom / Waterloo GLV)
        ("gallant_eprint.html", "https://eprint.iacr.org/search?q=Robert+Gallant"),
        ("lambert_eprint.html", "https://eprint.iacr.org/search?q=Robert+Lambert"),
        ("gallant_crossref.json", "https://api.crossref.org/works?query.author=Robert+Gallant&rows=20"),
        ("lambert_crossref.json", "https://api.crossref.org/works?query.author=Robert+J.+Lambert&rows=20"),
        # 7. Mike Bond (Cambridge PhD 2004 -> Cryptomathic)
        ("bond_cl_home.html", "https://www.cl.cam.ac.uk/~mkb23/"),
        ("bond_eprint.html", "https://eprint.iacr.org/search?q=Mike+Bond"),
        ("bond_crossref.json", "https://api.crossref.org/works?query.author=Mike+Bond&rows=25"),
        # 8. Joe Hurd (Cambridge PhD 2001 -> Friendster -> Galois)
        ("hurd_gilith.html", "https://www.gilith.com/"),
        ("hurd_crossref.json", "https://api.crossref.org/works?query.author=Joe+Hurd&rows=30"),
        # 9. Jason Waddle (UC Berkeley M.S. 2004)
        ("waddle_eprint.html", "https://eprint.iacr.org/search?q=Jason+Waddle"),
        ("waddle_crossref.json", "https://api.crossref.org/works?query.author=Jason+Waddle&rows=20"),
        # 10. Kai Wei (UC Berkeley 2005 WhoPay)
        ("wei_whopay_tr.html", "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/CSD-05-1386.html"),
        ("wei_whopay_tr.pdf", "https://www2.eecs.berkeley.edu/Pubs/TechRpts/2005/CSD-05-1386.pdf"),
        ("wei_crossref.json", "https://api.crossref.org/works?query.author=Kai+Wei&query.title=WhoPay&rows=10"),
    ]
    for fn, url in targets:
        fetch(fn, url, manifest)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print("Tier A 10-candidate forensic fetch complete.")

if __name__ == "__main__":
    main()
