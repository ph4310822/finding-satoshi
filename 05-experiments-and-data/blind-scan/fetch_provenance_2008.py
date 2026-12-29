#!/usr/bin/env python3
"""Directed source-acquisition for pre-2008 FileZilla and aMule.

Sources (in priority order):
  1. Debian snapshot service (https://snapshot.debian.org)  -- authoritative archive copies
  2. Upstream tarballs (SourceForge / filezilla-project)   -- parsed separately

This script only does source provenance. It never greps for any author keyword.
"""
import json, subprocess, hashlib, pathlib, sys, urllib.parse, time

BATCH = pathlib.Path(__file__).resolve().parent / "batch"
SNAP = "https://snapshot.debian.org"


def curl(url, out=None, tries=8):
    """Fetch url; return (http_code, path/bytes). Uses curl with retries."""
    cmd = ["curl", "-sS", "--location", "--retry", str(tries), "--retry-all-errors",
           "--retry-delay", "2", "--connect-timeout", "25", "--max-time", "600",
           "-w", "%{http_code}", "-o", out or "/dev/null", url]
    last = None
    for attempt in range(4):
        p = subprocess.run(cmd, capture_output=True, text=True)
        code = (p.stdout or "").strip().splitlines()[-1] if (p.stdout or "").strip() else "000"
        if p.returncode == 0 and code.startswith(("2", "3")):
            return code, None
        last = (code, p.stderr.strip()[-300:])
        time.sleep(3)
    return last[0], last[1]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def snapshot_srcfiles(pkg, ver):
    url = f"{SNAP}/mr/package/{urllib.parse.quote(pkg, safe='')}/{urllib.parse.quote(ver, safe='')}/srcfiles?fileinfo=1"
    tmp = BATCH / "_api_tmp.json"
    code, err = curl(url, str(tmp))
    if code != "200":
        raise RuntimeError(f"api {url} -> {code} {err}")
    return json.loads(tmp.read_text())


TARGETS = [
    # (deb source package, deb version, subdir)
    ("filezilla", "2.9.4+cvs20060919-1", "filezilla"),
    ("filezilla", "3.0.0~beta2-4", "filezilla"),
    ("amule", "1.2.6+rc8-4", "amule"),
    ("amule", "2.0.0-1", "amule"),
    ("amule", "2.1.3-1", "amule"),
]


def main():
    BATCH.mkdir(parents=True, exist_ok=True)
    records = []
    for pkg, ver, sub in TARGETS:
        d = BATCH / sub
        d.mkdir(parents=True, exist_ok=True)
        info = snapshot_srcfiles(pkg, ver)
        rows = []
        for h, infos in info["fileinfo"].items():
            for i in infos:
                if i["archive_name"] != "debian":
                    continue
                rows.append({"sha1": h, "name": i["name"], "size": i["size"],
                             "first_seen": i["first_seen"], "pool_path": i["path"].lstrip("/")})
        rows.sort(key=lambda r: r["name"])
        for r in rows:
            dest = d / r["name"]
            url = f"{SNAP}/file/{r['sha1']}"
            if dest.exists() and dest.stat().st_size == r["size"]:
                code = "200(cached)"
            else:
                code, err = curl(url, str(dest))
            rec = {"project": pkg, "deb_version": ver,
                   "file": str(dest.relative_to(BATCH.parent.parent.parent)),
                   "url": url, "snapshot_sha1": r["sha1"], "expected_size": r["size"],
                   "http": code, "first_seen_archive": r["first_seen"],
                   "pool_path": r["pool_path"]}
            if dest.exists():
                rec["size"] = dest.stat().st_size
                rec["sha1"] = sha1(dest)
                rec["sha1_matches_snapshot"] = rec["sha1"] == r["sha1"]
                rec["sha256"] = sha256(dest)
            else:
                rec["error"] = "download failed"
            records.append(rec)
            print(json.dumps(rec, ensure_ascii=False))
            sys.stdout.flush()
    (BATCH / "download-records-raw.json").write_text(json.dumps(records, indent=2, ensure_ascii=False))
    tmp = BATCH / "_api_tmp.json"
    if tmp.exists():
        tmp.unlink()
    print(f"\n{len(records)} files recorded")


if __name__ == "__main__":
    main()
