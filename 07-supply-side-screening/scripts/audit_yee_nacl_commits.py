#!/usr/bin/env python3
"""Fetch and audit Bennet S. Yee (bsy@google.com) 2008-2011 Native Client commit timestamps via Chromium Gitiles JSON API."""
import hashlib, json, os, socket, ssl, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

BASE_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening"
OUT_DIR = os.path.join(BASE_DIR, "raw", "profiles", "bennet_yee")
MANIFEST_PATH = os.path.join(BASE_DIR, "raw", "provenance_manifest_yee_nacl.json")
os.makedirs(OUT_DIR, exist_ok=True)
HEADERS = {"User-Agent": "Mozilla/5.0 AcademicProfileAudit/1.0"}
CTX = ssl.create_default_context()

def check_network():
    try:
        socket.getaddrinfo("chromium.googlesource.com", 443)
        return True
    except OSError:
        return False

def fetch_gitiles_json(url, fname, manifest):
    req = urllib.request.Request(url, headers=HEADERS)
    ts = datetime.now(timezone.utc).isoformat()
    with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
        status = resp.getcode()
        raw = resp.read()
    out_path = os.path.join(OUT_DIR, fname)
    with open(out_path, "wb") as f:
        f.write(raw)
    manifest.append({
        "file": f"profiles/bennet_yee/{fname}",
        "url": url,
        "status": status,
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "fetched_utc": ts,
    })
    text = raw.decode("utf-8", errors="replace")
    if text.startswith(")]}'"):
        text = text.split("\n", 1)[1]
    return json.loads(text)

def main():
    if not check_network():
        print("NETWORK_UNAVAILABLE", file=sys.stderr)
        sys.exit(2)
    manifest = []
    # Query Chromium Gitiles for native_client repo commits by author bsy@google.com (also try bsy@chromium.org / bsy)
    all_commits = {}
    for q_idx, author in enumerate(["bsy@google.com", "bsy@chromium.org"]):
        cursor = None
        for page in range(1, 15):
            params = {"format": "JSON", "n": "500", "author": author}
            if cursor:
                params["s"] = cursor
            url = "https://chromium.googlesource.com/native_client/src/native_client/+log/HEAD?" + urllib.parse.urlencode(params)
            fname = f"nacl_gitiles_{author.split('@')[1].split('.')[0]}_p{page}.json"
            try:
                data = fetch_gitiles_json(url, fname, manifest)
            except Exception as e:
                print(f"  [FAIL] {fname}: {e}")
                manifest.append({"file": f"profiles/bennet_yee/{fname}", "url": url, "status": f"ERROR: {e}", "bytes": 0, "sha256": None, "fetched_utc": datetime.now(timezone.utc).isoformat()})
                break
            logs = data.get("log", [])
            print(f"  [OK] {fname}: {len(logs)} commits (next={data.get('next')})")
            for c in logs:
                all_commits[c["commit"]] = c
            cursor = data.get("next")
            if not cursor or not logs:
                break
            time.sleep(0.35)

    summary_path = os.path.join(OUT_DIR, "nacl_bsy_commits_merged.json")
    with open(summary_path, "w") as f:
        json.dump(list(all_commits.values()), f, indent=2)
    with open(MANIFEST_PATH, "w") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Total unique bsy commits fetched: {len(all_commits)}")

if __name__ == "__main__":
    main()
