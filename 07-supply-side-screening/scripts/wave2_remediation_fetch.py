#!/usr/bin/env python3
"""Fetch Wave 2 open CSAIL solo theses (Robertson, Chau) & verify Schneider/Cohen/Moy primary records.
Strictly ZERO requests to dspace.mit.edu.
"""
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_wave2/remediation"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

def fetch(url, timeout=30):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.geturl(), r.read()

manifest = []

def save(fname, url):
    rec = {"file": fname, "url": url, "status": None, "bytes": 0}
    try:
        st, final_u, data = fetch(url)
        rec["status"] = st
        rec["final_url"] = final_u
        rec["bytes"] = len(data)
        rec["sha256"] = hashlib.sha256(data).hexdigest()
        p = os.path.join(OUT, fname)
        with open(p, "wb") as f:
            f.write(data)
        rec["path"] = p
        print(f"[OK {st}] {fname}: {len(data):,} bytes")
        manifest.append(rec)
        return data
    except Exception as e:
        rec["error"] = str(e)
        print(f"[ERR] {fname}: {e}")
        manifest.append(rec)
        return None

# 1. Discover & download James Stewart Robertson's solo Melody thesis from pdos.csail.mit.edu
for idx_name, idx_url in [
    ("pdos_chord_archive.html", "https://pdos.csail.mit.edu/archive/chord/"),
    ("pdos_papers.html", "https://pdos.csail.mit.edu/papers.html"),
]:
    pdos_idx = save(idx_name, idx_url)
    if pdos_idx:
        html = pdos_idx.decode("utf-8", errors="ignore")
        matches = re.findall(r'href="([^"]*(?:melody|robertson)[^"]*)"', html, re.I)
        print(f"{idx_name} Melody/Robertson links:", matches[:10])
        got_pdf = False
        for m in matches:
            if m.lower().endswith(".pdf"):
                full_u = urllib.parse.urljoin(idx_url, m)
                save("robertson_melody_2003.pdf", full_u)
                got_pdf = True
                break
        if got_pdf:
            break

# 2. Discover & download David Chi-Shing Chau's solo May 2005 BS thesis from groups.csail.mit.edu/cis/theses.html
cis_html = save("cis_theses.html", "https://groups.csail.mit.edu/cis/theses.html")
if cis_html:
    html = cis_html.decode("utf-8", errors="ignore")
    matches = re.findall(r'href="([^"]*(?:chau|phishing|trust)[^"]*)"', html, re.I)
    print("CIS Chau links:", matches[:10])
    for m in matches:
        if m.lower().endswith(".pdf"):
            full_u = urllib.parse.urljoin("https://groups.csail.mit.edu/cis/theses.html", m)
            save("chau_bs_thesis_2005.pdf", full_u)
            break

# 3. Verify William Robert Schneider -> wrschneider & MIT ZBT
save("wrschneider_github_user.json", "https://api.github.com/users/wrschneider")
save("wrschneider_github_io.html", "https://wrschneider.github.io/")
save("wrschneider_devto.html", "https://dev.to/wrschneider")
save("wrschneider_pitchpipe_repo.json", "https://api.github.com/repos/wrschneider/pitchpipe")
save("zbt_mit_home.html", "https://zbt.mit.edu/")

# 4. Archive Jeffrey Cohen Mystery Hunt / Cuckoo Hashing & Melanie Moy public records
save("cohen_mystery_hunt_index.html", "https://devjoe.appspot.com/huntindex/author/cohenjef.html")

with open(os.path.join(OUT, "remediation_wave2_manifest.json"), "w") as f:
    json.dump(manifest, f, indent=2)
