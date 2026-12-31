#!/usr/bin/env python3
"""Archive primary-source remediation URLs flagged by Independent Critic Agent #1."""
import hashlib
import json
import os
import urllib.request

OUT = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/zero_neg_4/remediation"
os.makedirs(OUT, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

URLS = [
    ("stine_github_user.json", "https://api.github.com/users/dstine"),
    ("stine_github_repos.json", "https://api.github.com/users/dstine/repos?per_page=100"),
    ("stine_kappasigma_home.html", "https://kappasigma.mit.edu/"),
    ("stine_kappasigma_alumni.html", "https://kappasigma.mit.edu/alumni/"),
    ("stine_kappasigma_brothers.html", "https://kappasigma.mit.edu/brothers/"),
    ("stine_kappasigma_tree.html", "https://kappasigma.mit.edu/family-tree/"),
    ("figueroa_mit_news_1994.html", "https://news.mit.edu/1994/awards3-0504"),
]

res = []
for fn, u in URLS:
    rec = {"file": fn, "url": u, "status": None, "bytes": 0}
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as r:
            data = r.read()
            rec["status"] = r.status
            rec["final_url"] = r.geturl()
            rec["bytes"] = len(data)
            rec["sha256"] = hashlib.sha256(data).hexdigest()
            p = os.path.join(OUT, fn)
            with open(p, "wb") as f:
                f.write(data)
            rec["path"] = p
    except Exception as e:
        rec["error"] = str(e)
    res.append(rec)
    print(f"{fn}: status={rec['status']} bytes={rec['bytes']} err={rec.get('error')}")

with open(os.path.join(OUT, "remediation_manifest.json"), "w") as f:
    json.dump(res, f, indent=2)
