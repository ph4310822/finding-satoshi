#!/usr/bin/env python3
"""
Batch Deep OSINT & Forensic Fetch for remaining Group 1B (#10 Burstein, #02 Yee)
and Group 2 (#13 Stadler, #03 Parnell, #04 Liskov, #05 Brown, #06 Serjantov).
Targets ONLY public open-web records: RDAP, Wayback CDX/snapshots, public MIT/UCB/ETH/WM/Cambridge
homepages, IETF RFC/mailing list archives, and GitHub/Mastodon public endpoints.
"""
import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone

BASE = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/group1b2_deep"
os.makedirs(BASE, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "*/*",
}

TARGETS = [
    # --- #10 Jeffrey Robert Burstein ---
    ("burstein_wb_cdx_mit.json", "https://web.archive.org/cdx/search/cdx?url=web.mit.edu/jburst/*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("burstein_wb_cdx_media.json", "https://web.archive.org/cdx/search/cdx?url=media.mit.edu/~jburst/*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("burstein_rfc6287.txt", "https://www.rfc-editor.org/rfc/rfc6287.txt"),
    ("burstein_rdap_com.json", "https://rdap.verisign.com/com/v1/domain/jburst.com"),

    # --- #02 Dr. Bennet S. Yee ---
    ("yee_rdap_org.json", "https://rdap.publicinterestregistry.org/rdap/domain/bennetyee.org"),
    ("yee_wb_cdx_home.json", "https://web.archive.org/cdx/search/cdx?url=www.bennetyee.org/&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=80"),
    ("yee_blog_feed.json", "https://tamecard.blogspot.com/feeds/posts/default?alt=json&max-results=100"),
    ("yee_mastodon_statuses.json", "https://mathstodon.xyz/api/v1/accounts/lookup?acct=bsy"),
    ("yee_us5768385_google.html", "https://patents.google.com/patent/US5768385A/en"),

    # --- #13 Dr. Markus A. Stadler ---
    ("stadler_wb_cdx_ethz.json", "https://web.archive.org/cdx/search/cdx?url=www.inf.ethz.ch/personal/stadler/*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("stadler_rdap_cyone.json", "https://rdap.nic.ch/domain/cyone.ch"),
    ("stadler_eth_thesis_oa.json", "https://api.openalex.org/works?search=Markus+Stadler+ETH+blind+signature+OR+payment&per-page=25"),

    # --- #03 Todd C. Parnell ---
    ("parnell_wb_cdx_mit.json", "https://web.archive.org/cdx/search/cdx?url=web.mit.edu/tparnell/*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("parnell_wb_cdx_vecna.json", "https://web.archive.org/cdx/search/cdx?url=www.vecna.com/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=30"),
    ("parnell_apache_jira.json", "https://issues.apache.org/jira/rest/api/2/search?jql=text~%22tparnell%22+OR+text~%22Todd+Parnell%22&maxResults=20"),

    # --- #04 Dr. Moses D. Liskov ---
    ("liskov_wb_cdx_wm.json", "https://web.archive.org/cdx/search/cdx?url=www.cs.wm.edu/~mliskov/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=80"),
    ("liskov_wb_cdx_mit.json", "https://web.archive.org/cdx/search/cdx?url=theory.lcs.mit.edu/~mliskov/*&output=json&fl=timestamp,original,statuscode&limit=50"),
    ("liskov_rdap_com.json", "https://rdap.verisign.com/com/v1/domain/mliskov.com"),

    # --- #05 Dr. Daniel R. L. Brown ---
    ("brown_sec2_v1.pdf", "https://www.secg.org/SEC2-Ver-1.0.pdf"),
    ("brown_rfc5480.txt", "https://www.rfc-editor.org/rfc/rfc5480.txt"),
    ("brown_rfc5753.txt", "https://www.rfc-editor.org/rfc/rfc5753.txt"),
    ("brown_rfc5915.txt", "https://www.rfc-editor.org/rfc/rfc5915.txt"),
    ("brown_wb_cdx_certicom.json", "https://web.archive.org/cdx/search/cdx?url=www.certicom.com/index.php/research*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=40"),

    # --- #06 Dr. Andrei Serjantov ---
    ("serjantov_wb_cdx_cam.json", "https://web.archive.org/cdx/search/cdx?url=www.cl.cam.ac.uk/~aas23/*&output=json&fl=timestamp,original,statuscode&collapse=timestamp:6&limit=80"),
    ("serjantov_cam_tr594.pdf", "https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-594.pdf"),
]

manifest = []
for fname, url in TARGETS:
    out_path = os.path.join(BASE, fname)
    entry = {
        "file": fname,
        "url": url,
        "fetched_utc": datetime.now(timezone.utc).isoformat(),
    }
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = resp.read()
            status = getattr(resp, "status", 200)
            with open(out_path, "wb") as f:
                f.write(data)
            entry["status"] = status
            entry["bytes"] = len(data)
            entry["sha256"] = hashlib.sha256(data).hexdigest()
            print(f"[OK {status}] {fname}: {len(data):,} bytes")
    except urllib.error.HTTPError as e:
        entry["status"] = e.code
        entry["error"] = str(e)
        print(f"[HTTP {e.code}] {fname}: {e}")
    except Exception as e:
        entry["status"] = None
        entry["error"] = str(e)
        print(f"[ERR] {fname}: {e}")
    manifest.append(entry)
    time.sleep(0.35)

with open(os.path.join(BASE, "provenance_manifest_group1b2_deep.json"), "w") as f:
    json.dump(manifest, f, indent=2)
print("Done batch fetch.")
