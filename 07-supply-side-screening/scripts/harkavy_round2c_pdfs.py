#!/usr/bin/env python3
"""Download Michael Harkavy's remaining primary PDFs directly from Doug Tygar's UC Berkeley EECS archive."""
import json
import ssl
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_harkavy_deep/round2b")
CTX = ssl.create_default_context()
HEADERS = {"User-Agent": "Mozilla/5.0"}

URLS = {
    "cmu_cs_96_156.pdf": "https://people.eecs.berkeley.edu/~tygar/papers/Anonymous_atomic_transactions/CMU-CS-96-156.pdf",
    "anon_atom_conf_1996.pdf": "https://people.eecs.berkeley.edu/~tygar/papers/Anonymous_atomic_transactions/actual_conference_version.pdf",
    "anon_atom_harkavy_combined.pdf": "https://people.eecs.berkeley.edu/~tygar/papers/Anonymous_atomic_transactions/anon.atom.harkavy.combined.pdf",
    "ieice_1999_multiround_auctions.pdf": "https://people.eecs.berkeley.edu/~tygar/papers/Multi-round_anonymous_auction_protocols/IEIC_multiround_anonymous_auction_protocols.pdf",
    "notes_2nd_usenix_ec96.pdf": "https://people.eecs.berkeley.edu/~tygar/papers/Notes_2nd_USENIX_workshop.pdf",
}

res = {}
for fn, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
            data = r.read()
            (OUT_DIR / fn).write_bytes(data)
            res[fn] = {"url": u, "status": r.status, "bytes": len(data)}
            print(f"[{r.status}] {fn}: {len(data)} bytes")
    except Exception as e:
        res[fn] = {"url": u, "error": str(e)}
        print(f"[ERR] {fn}: {e}")

(OUT_DIR / "manifest_pdfs.json").write_text(json.dumps(res, indent=2))
