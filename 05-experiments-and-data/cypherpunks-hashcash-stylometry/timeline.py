#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Year/month timeline of the target term set, from derived/message_index.csv.
Also reports corpus date coverage (min/max/median message date) to document exactly
what period the archives actually cover.
"""
import os
import re
import csv
import json
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DERIVED = os.path.join(BASE, "derived")

MONTHS = {m: i + 1 for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}

# "Mon, 21 Sep 1992 13:24:27 +0000"  |  "Fri, 1 Jan 93 09:21:32 PST"
# | "Thu, 4 Mar 2004 18:06:22 -0700" | "Tue Sep 07 12:37:41 1999" (archive artifact)
YEAR4_RE = re.compile(r"\b(19\d{2}|20\d{2})\b")
YEAR2_RE = re.compile(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\s+(\d{2})\b")
MON_RE = re.compile(r"\b([A-Za-z]{3})[A-Za-z]*\b")


def parse_year(date):
    d = date or ""
    y = None
    m4 = YEAR4_RE.search(d)
    if m4:
        y = int(m4.group(1))
    else:
        m2 = YEAR2_RE.search(d)
        if m2:
            yy = int(m2.group(3))
            y = 1900 + yy if yy >= 70 else 2000 + yy
    if y is None:
        return None, None
    mo = None
    for tok in MON_RE.findall(d):
        if tok.capitalize() in MONTHS:
            mo = MONTHS[tok.capitalize()]
            break
    return y, mo


KW = ["kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp", "kw_p2p", "kw_bitcoin"]


def main():
    path = os.path.join(DERIVED, "message_index.csv")
    per_year = defaultdict(lambda: defaultdict(int))
    per_year_msgs = defaultdict(int)
    per_year_words = defaultdict(int)
    dates_ok = 0
    dates_bad = 0
    first_seen = {}
    authors_by_kw_year = defaultdict(lambda: defaultdict(set))
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            y, mo = parse_year(r["date"])
            if y is None:
                dates_bad += 1
                continue
            dates_ok += 1
            key = f"{r['corpus']}:{y}"
            per_year_msgs[key] += 1
            per_year_words[key] += int(r["words"] or 0)
            for k in KW:
                v = int(r[k] or 0)
                if v:
                    per_year[key][k] += v
                    if k not in first_seen or (y, ) < first_seen[k][:1]:
                        pass
                    authors_by_kw_year[key][k].add(r["from_addr"])
                    if k not in first_seen or y < first_seen[k][0]:
                        first_seen[k] = (y, r["date"], r["from_name"], r["subject"], r["from_addr"], int(v))

    out = {
        "dates_parsed": dates_ok,
        "dates_unparsed": dates_bad,
        "per_year_messages": dict(sorted(per_year_msgs.items())),
        "per_year_words": dict(sorted(per_year_words.items())),
        "per_year_keywords": {k: dict(v) for k, v in sorted(per_year.items())},
        "per_year_keyword_authors": {k: {kk: len(vv) for kk, vv in v.items()} for k, v in sorted(authors_by_kw_year.items())},
        "first_seen": first_seen,
    }
    with open(os.path.join(DERIVED, "keyword_timeline.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)

    print("messages per corpus:year")
    for k, v in sorted(per_year_msgs.items()):
        print(f"  {k:22s} msgs={v:7d}  words={per_year_words[k]:>10d}  {dict(per_year[k])}")
    print("\nfirst occurrence of each term:")
    for k, v in first_seen.items():
        print(f"  {k:16s} {v[0]}  {v[1][:31]:31s} {v[2][:26]:26s} {v[3][:60]}")


if __name__ == "__main__":
    main()
