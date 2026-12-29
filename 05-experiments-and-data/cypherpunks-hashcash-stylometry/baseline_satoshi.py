#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compute the Satoshi Nakamoto baseline with the SAME scanner/counters used for
cypherpunks + hashcash, using the local metzdowd "cryptography" mailing list
mbox corpus (pilot-mailfilter/*.txt.gz, 2004-2008) already on disk.

This makes the profile comparison apples-to-apples (identical code, identical
definitions) instead of mixing numbers from two different implementations.
"""
import os
import re
import json
import glob
import importlib.util
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sty", os.path.join(BASE, "stylometry.py"))
sty = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sty)

CORPUS = os.path.join(os.path.dirname(BASE), "pilot-mailfilter")
OUT = os.path.join(BASE, "derived")
os.makedirs(OUT, exist_ok=True)

files = sorted(glob.glob(os.path.join(CORPUS, "*.txt.gz")))
print("metzdowd monthly files:", len(files), files[0] if files else None, "..", files[-1] if files else None)

TARGET_NAME = re.compile(r"satoshi\s+nakamoto", re.I)

authors = {}
n_msgs = 0
for path in files:
    per = 0
    for hdr, body in sty.iter_mbox(path):
        h = sty.parse_headers(hdr)
        name, addr = sty.split_from(h.get("from", ""))
        if not addr:
            continue
        text = sty.norm_text(sty.strip_quotes_and_sig(body))
        c = sty.scan_text(text)
        acc = authors.setdefault(addr, sty.AuthorAcc())
        acc.emails_seen[name] += 1
        acc.add(c, h.get("date", ""), h.get("message-id", ""))
        n_msgs += 1
        per += 1
    print(f"  {os.path.basename(path):22s} {per:5d} msgs", flush=True)

print("total metzdowd msgs:", n_msgs, "authors:", len(authors))


def row_for(addr, acc):
    C = acc.counters
    hist = C.get("sent_len_hist")
    median = None
    if hist:
        total = sum(hist.values())
        cum = 0
        for length, cnt in sorted(hist.items()):
            cum += cnt
            if cum >= total / 2.0:
                median = length
                break
    words = C["words"]
    b = C["sent_boundaries"]
    dh, dp = C["email_hyphen"], C["email_plain"]
    return {
        "addr": addr,
        "best_name": acc.emails_seen.most_common(1)[0][0] if acc.emails_seen else "",
        "messages": acc.msgs,
        "words": words,
        "sent_boundaries": b,
        "sent_double": C["sent_double"],
        "double_space_rate": round(C["sent_double"] / b, 4) if b else None,
        "avg_sent_len": round(words / C["sentences"], 2) if C["sentences"] else None,
        "median_sent_len": median,
        "em_dash": C["em_dash"],
        "en_dash": C["en_dash"],
        "emdash_per_10k": round(C["em_dash"] * 10000.0 / words, 2) if words else None,
        "double_hyphen_sp": C["double_hyphen_sp"],
        "ellipsis_dots": C["ellipsis_dots"],
        "email_hyphen": dh,
        "email_plain": dp,
        "email_hyphen_share": round(dh / (dh + dp), 4) if (dh + dp) else None,
        "I": C["I"],
        "we_our_us": C["we"],
        "I_share": round(C["I"] / (C["I"] + C["we"]), 4) if (C["I"] + C["we"]) else None,
        "contractions": C["contractions"],
        "abbrev_per_1000": round(C["contractions"] * 1000.0 / words, 2) if words else None,
        "kw_hashcash": C["kw_hashcash"],
        "kw_bmoney": C["kw_bmoney"],
        "kw_bitgold": C["kw_bitgold"],
        "kw_ecash": C["kw_ecash"],
        "kw_timestamp": C["kw_timestamp"],
        "kw_p2p": C["kw_p2p"],
        "kw_bitcoin": C["kw_bitcoin"],
        "kw_money": C["kw_money"],
        "kw_trust": C["kw_trust"],
    }


sat = []
allrows = []
for addr, acc in authors.items():
    name = acc.emails_seen.most_common(1)[0][0] if acc.emails_seen else ""
    r = row_for(addr, acc)
    allrows.append(r)
    if TARGET_NAME.search(name) or TARGET_NAME.search(addr):
        sat.append(r)

print("\n=== Satoshi Nakamoto rows in metzdowd corpus ===")
for r in sat:
    print(json.dumps(r, indent=1, ensure_ascii=False))

# population comparison set for the same list: same period, top authors
allrows.sort(key=lambda r: -r["words"])
with open(os.path.join(OUT, "metzdowd_satoshi_baseline.json"), "w", encoding="utf-8") as fh:
    json.dump({"satoshi": sat, "population": allrows[:400]}, fh, indent=1, ensure_ascii=False)
print("\nwrote derived/metzdowd_satoshi_baseline.json")
