#!/usr/bin/env python3
"""Probe harness: fetch URLs, log status/size/content-type/snippet as evidence.

Usage: probe.py <targets.json> [outprefix]
targets.json: [{"label": "...", "url": "...", "note": "..."}]
Writes <outprefix>.jsonl (one record per target) and <outprefix>.bodies/<n>.body
"""
import json, os, re, sys, time, urllib.request, urllib.error, gzip, io, ssl, html

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

def clean(txt, n=600):
    txt = re.sub(r"(?is)<script.*?</script>", " ", txt)
    txt = re.sub(r"(?is)<style.*?</style>", " ", txt)
    txt = re.sub(r"(?s)<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt[:n]

def fetch(url, timeout=int(os.environ.get("PROBE_TIMEOUT","12")), maxbytes=400000):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, identity",
    })
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            raw = r.read(maxbytes)
            enc = r.headers.get("Content-Encoding", "")
            if enc == "gzip":
                try:
                    raw = gzip.decompress(raw)
                except Exception:
                    pass
            body = raw.decode("utf-8", "replace")
            return {
                "ok": True, "status": r.status, "final_url": r.url,
                "ctype": r.headers.get("Content-Type", ""),
                "len": len(raw), "ms": int((time.time() - t0) * 1000),
                "body": body,
            }
    except urllib.error.HTTPError as e:
        try:
            raw = e.read(100000)
            body = raw.decode("utf-8", "replace")
        except Exception:
            body = ""
        return {"ok": False, "status": e.code, "final_url": url,
                "ctype": e.headers.get("Content-Type", "") if e.headers else "",
                "len": len(body), "ms": int((time.time() - t0) * 1000),
                "body": body, "err": "HTTPError"}
    except Exception as e:
        return {"ok": False, "status": None, "final_url": url, "ctype": "", "len": 0,
                "ms": int((time.time() - t0) * 1000), "body": "",
                "err": f"{type(e).__name__}: {e}"}

def main():
    targets = json.load(open(sys.argv[1]))
    prefix = sys.argv[2] if len(sys.argv) > 2 else "out"
    bdir = prefix + ".bodies"
    os.makedirs(bdir, exist_ok=True)
    recs = []
    for i, t in enumerate(targets):
        r = fetch(t["url"])
        body = r.pop("body", "")
        r["label"] = t.get("label", t["url"])
        r["url"] = t["url"]
        r["note"] = t.get("note", "")
        r["snippet"] = clean(body)
        if body:
            with open(f"{bdir}/{i:03d}.body", "w") as f:
                f.write(body)
            r["body_file"] = f"{bdir}/{i:03d}.body"
        recs.append(r)
        st = r["status"] if r["status"] else r.get("err", "")[:40]
        print(f"[{i:02d}] {r['label'][:42]:44s} {str(st):8s} len={r['len']:7d} {r['ctype'][:30]}")
        sys.stdout.flush()
    with open(prefix + ".jsonl", "w") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n== wrote {prefix}.jsonl ({len(recs)} records) ==")

if __name__ == "__main__":
    main()
