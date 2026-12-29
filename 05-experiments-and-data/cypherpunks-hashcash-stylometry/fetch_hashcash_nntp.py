#!/usr/bin/env python3
"""
Fetch the hashcash mailing list archive from Gmane NNTP (gmane.mail.spam.hashcash)
and store it as an mbox file. Also logs protocol evidence.

Usage: python3 fetch_hashcash_nntp.py
"""
import socket
import os
import sys
import time
import json

HOST = "news.gmane.io"
PORT = 119
GROUP = "gmane.mail.spam.hashcash"

OUTDIR = "cypherpunks-hashcash-stylometry/raw/hashcash"
EVDIR = "cypherpunks-hashcash-stylometry/evidence"
os.makedirs(OUTDIR, exist_ok=True)
os.makedirs(EVDIR, exist_ok=True)

evidence = {"host": HOST, "port": PORT, "group": GROUP, "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


class NNTP:
    def __init__(self, host, port, timeout=60):
        self.sock = socket.create_connection((host, port), timeout=timeout)
        self.sock.settimeout(timeout)
        self.f = self.sock.makefile("rb")
        self.banner = self._readline()

    def _readline(self):
        line = self.f.readline()
        if not line:
            raise EOFError("connection closed")
        return line.decode("utf-8", "replace").rstrip("\r\n")

    def cmd(self, line):
        self.sock.sendall(line.encode("ascii") + b"\r\n")
        return self._readline()

    def read_block(self):
        """Read a dot-terminated multi-line response body."""
        out = []
        while True:
            raw = self.f.readline()
            if not raw:
                raise EOFError("closed mid-block")
            s = raw.decode("utf-8", "surrogateescape").rstrip("\r\n")
            if s == ".":
                break
            if s.startswith(".."):
                s = s[1:]
            out.append(s)
        return "\n".join(out)


def main():
    n = NNTP(HOST, PORT)
    evidence["banner"] = n.banner
    print("BANNER:", n.banner)

    g = n.cmd(f"GROUP {GROUP}")
    evidence["group_response"] = g
    print("GROUP:", g)
    # 211 count low high name
    parts = g.split()
    if not parts[0].startswith("211"):
        print("group failed", g)
        sys.exit(1)
    count, low, high = int(parts[1]), int(parts[2]), int(parts[3])

    # Full overview
    ov = n.cmd(f"XOVER {low}-{high}")
    print("XOVER:", ov[:100])
    evidence["xover_response"] = ov[:200]
    if not ov.startswith("224"):
        print("xover failed")
        sys.exit(1)
    overview = n.read_block().splitlines()
    evidence["xover_rows"] = len(overview)
    print("overview rows:", len(overview))

    with open(os.path.join(EVDIR, "nntp-xover-hashcash.tsv"), "w") as fh:
        fh.write("num\tsubject\tfrom\tdate\tmessage_id\treferences\tbytes\tlines\n")
        fh.write("--- raw XOVER header: %s ---\n" % ov)
        for row in overview:
            fh.write(row + "\n")

    nums = []
    for row in overview:
        cols = row.split("\t")
        if cols and cols[0].strip().isdigit():
            nums.append(int(cols[0].strip()))
    print("article numbers:", len(nums), "first", min(nums), "last", max(nums))

    mbox_path = os.path.join(OUTDIR, "hashcash-gmane-nntp.mbox")
    got = 0
    failed = []
    t0 = time.time()
    with open(mbox_path, "w", encoding="utf-8", errors="replace") as mbox:
        for i, num in enumerate(nums):
            r = n.cmd(f"ARTICLE {num}")
            if not r.startswith("220"):
                failed.append((num, r))
                continue
            body = n.read_block()
            # article starts with headers then blank line then body
            mbox.write("From MAILER-DAEMON Thu Jan  1 00:00:00 1970\n")
            mbox.write(body + "\n\n")
            got += 1
            if got % 100 == 0:
                print(f"  fetched {got}/{len(nums)}  ({time.time()-t0:.1f}s)", flush=True)
            if i % 200 == 199:
                time.sleep(1.0)
    print("fetched:", got, "failed:", len(failed))
    evidence["articles_fetched"] = got
    evidence["articles_failed"] = len(failed)
    evidence["failed_detail"] = failed[:20]
    evidence["mbox_path"] = mbox_path
    evidence["elapsed_s"] = round(time.time() - t0, 1)

    try:
        q = n.cmd("QUIT")
        evidence["quit"] = q
    except Exception:
        pass

    with open(os.path.join(EVDIR, "hashcash-nntp-evidence.json"), "w") as fh:
        json.dump(evidence, fh, indent=2, ensure_ascii=False)
    print("wrote", os.path.join(EVDIR, "hashcash-nntp-evidence.json"))


if __name__ == "__main__":
    main()
