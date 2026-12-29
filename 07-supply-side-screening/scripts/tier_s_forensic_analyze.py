#!/usr/bin/env python3
"""
Tier S Forensic Analyzer (Local / Sandboxed)
Parses all 25 primary-source snapshots in raw/tier_s/ plus local repository
Satoshi reference dates, emitting:
  - Detailed stdout audit for all 9 Tier S core candidates
  - data/tier_s_forensic_audit.json (structured primary facts, 2008-2011 timestamps,
    hour-of-day distributions, and timeline conflict analysis)
"""

import glob
import html
import json
import os
import re
from collections import Counter
from datetime import datetime

RAW_TS = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/tier_s"
DATA_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data"


def clean(s):
    s = html.unescape(s or "")
    s = re.sub(r"<script[^>]*>.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style[^>]*>.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_eprint_search(fn):
    p = os.path.join(RAW_TS, fn)
    if not os.path.exists(p):
        return []
    txt = open(p, errors="ignore").read()
    block_re = re.compile(
        r'href="/(\d{4}/\d+)"[^>]*>\1</a>.*?'
        r'Last updated:&nbsp;\s*([0-9-]+).*?'
        r'<div class="papertitle">(.*?)</div>.*?'
        r'<div class="summaryauthors">(.*?)</div>',
        re.S | re.I,
    )
    rows = []
    for m in block_re.finditer(txt):
        eid, upd, title, auth = m.group(1), m.group(2).strip(), clean(m.group(3)), clean(m.group(4))
        yr = int(eid.split("/")[0])
        rows.append({"id": eid, "year": yr, "last_updated": upd, "title": title, "authors": auth})
    return rows


def analyze():
    out = {}

    # 1. Sean Rhea — GoldenCheetah commits 2008-2011
    print("=== 1. SEAN RHEA (GoldenCheetah GitHub Commits 2008-2011) ===")
    gc_all = []
    seen_sha = set()
    for fn in ["sean_rhea_gc_commits_2008_2009.json", "sean_rhea_gc_commits_2008_2011.json"]:
        p = os.path.join(RAW_TS, fn)
        if os.path.exists(p):
            for c in json.load(open(p)):
                if c["sha"] not in seen_sha:
                    seen_sha.add(c["sha"])
                    gc_all.append(c)
    sean_commits = []
    other_authors = Counter()
    for c in gc_all:
        au = c.get("commit", {}).get("author", {})
        nm = au.get("name", "")
        em = au.get("email", "")
        dt = au.get("date", "")
        msg = (c.get("commit", {}).get("message", "") or "").splitlines()[0][:80]
        if "rhea" in nm.lower() or "rhea" in em.lower():
            sean_commits.append({"sha": c["sha"][:8], "date_utc": dt, "name": nm, "email": em, "msg": msg})
        else:
            other_authors[nm] += 1
    sean_commits.sort(key=lambda x: x["date_utc"])
    hours = Counter(int(x["date_utc"][11:13]) for x in sean_commits if len(x["date_utc"]) >= 13)
    by_month = Counter(x["date_utc"][:7] for x in sean_commits)
    # Check Satoshi sleep window (05:00-11:00 UTC)
    in_satoshi_sleep = sum(hours[h] for h in range(5, 11))
    print(f"  Total GC commits fetched: {len(gc_all)} | Sean Rhea commits: {len(sean_commits)}")
    if sean_commits:
        print(f"  Sean commit span: {sean_commits[0]['date_utc']} -> {sean_commits[-1]['date_utc']}")
        print(f"  Sean emails used: {sorted(set(x['email'] for x in sean_commits))}")
        print(f"  By month: {dict(sorted(by_month.items()))}")
        print(f"  UTC hour distribution (0-23): {dict(sorted(hours.items()))}")
        print(f"  Commits during Satoshi's 05:00-11:00 UTC sleep trough: {in_satoshi_sleep}/{len(sean_commits)}")
        print("  Sample commits around key Satoshi dates (Aug 2008 - Dec 2010):")
        for x in sean_commits[:12]:
            print(f"    {x['date_utc']} | {x['msg']}")
    out["sean_rhea"] = {
        "total_gc_fetched": len(gc_all),
        "sean_commit_count": len(sean_commits),
        "span": [sean_commits[0]["date_utc"], sean_commits[-1]["date_utc"]] if sean_commits else [],
        "by_month": dict(sorted(by_month.items())),
        "utc_hours": dict(sorted(hours.items())),
        "commits_in_satoshi_05_11_utc": in_satoshi_sleep,
        "sample_commits": sean_commits[:20],
    }

    # 2. Todd C. Parnell — Apache JIRA MATH-120 & Commons Math Commits
    print("\n=== 2. TODD C. PARNELL (Apache JIRA MATH-120 & Commons Math) ===")
    jira = json.load(open(os.path.join(RAW_TS, "todd_parnell_jira_math120.json")))
    jf = jira.get("fields", {})
    print("  MATH-120 summary:", jf.get("summary"))
    print("  Created:", jf.get("created"), "| Updated:", jf.get("updated"), "| Resolved:", jf.get("resolutiondate"))
    print("  Reporter:", (jf.get("reporter") or {}).get("displayName"), "| Creator:", (jf.get("creator") or {}).get("displayName"))
    comments = (jf.get("comment") or {}).get("comments") or []
    print(f"  Comments count: {len(comments)}")
    todd_comments = []
    for cm in comments:
        au = (cm.get("author") or {}).get("displayName", "")
        cr = cm.get("created", "")
        body = (cm.get("body") or "").replace("\r", " ").replace("\n", " ")[:140]
        print(f"    [{cr}] {au}: {body}")
        if "parnell" in au.lower():
            todd_comments.append({"created": cr, "author": au, "body": body})
    cm_commits = []
    for fn in ["todd_parnell_commons_math_commits.json", "todd_parnell_commons_math_commits_v2.json"]:
        rows = json.load(open(os.path.join(RAW_TS, fn)))
        if isinstance(rows, list):
            for c in rows:
                au = c.get("commit", {}).get("author", {})
                msg = (c.get("commit", {}).get("message", "") or "").replace("\n", " ")[:110]
                cm_commits.append({"date": au.get("date"), "author": au.get("name"), "msg": msg})
    print(f"  PascalDistributionImpl.java commits found: {len(cm_commits)}")
    for c in cm_commits[:6]:
        print(f"    {c['date']} | {c['author']} | {c['msg']}")
    out["todd_parnell"] = {
        "jira_summary": jf.get("summary"),
        "jira_created": jf.get("created"),
        "jira_resolved": jf.get("resolutiondate"),
        "todd_comments": todd_comments,
        "commits_sample": cm_commits[:10],
    }

    # 3. Michael Szydlo — szydlo.com
    print("\n=== 3. MICHAEL SZYDLO (szydlo.com primary page) ===")
    sz_txt = open(os.path.join(RAW_TS, "michael_szydlo_home.html"), errors="ignore").read()
    sz_links = re.findall(r'href=["\']([^"\']+)["\']', sz_txt, re.I)
    sz_clean = clean(sz_txt)
    print("  Links:", sz_links[:20])
    print("  Clean text (first 1600 chars):\n   ", sz_clean[:1600])
    sz_ep = parse_eprint_search("eprint_search_szydlo.html")
    print(f"  ePrint entries: {len(sz_ep)} ->", [(x["id"], x["last_updated"], x["title"][:45]) for x in sz_ep[:10]])
    out["michael_szydlo"] = {"links": sz_links[:30], "text_excerpt": sz_clean[:2500], "eprint": sz_ep}

    # 4. Jonathan Herzog — jonathanherzog.com
    print("\n=== 4. JONATHAN HERZOG (jonathanherzog.com primary page) ===")
    jh_txt = open(os.path.join(RAW_TS, "jonathan_herzog_home.html"), errors="ignore").read()
    jh_links = re.findall(r'href=["\']([^"\']+)["\']', jh_txt, re.I)
    jh_clean = clean(jh_txt)
    print("  Links:", jh_links[:20])
    print("  Clean text (first 1600 chars):\n   ", jh_clean[:1600])
    jh_ep = parse_eprint_search("eprint_search_herzog.html")
    print(f"  ePrint entries: {len(jh_ep)} ->", [(x["id"], x["last_updated"], x["title"][:45]) for x in jh_ep[:10]])
    out["jonathan_herzog"] = {"links": jh_links[:30], "text_excerpt": jh_clean[:2500], "eprint": jh_ep}

    # 5. Bennet S. Yee — bennetyee.org
    print("\n=== 5. BENNET S. YEE (bennetyee.org primary page) ===")
    by_txt = open(os.path.join(RAW_TS, "bennet_yee_home.html"), errors="ignore").read()
    by_links = re.findall(r'href=["\']([^"\']+)["\']', by_txt, re.I)
    by_clean = clean(by_txt)
    print("  Links:", by_links[:20])
    print("  Clean text (first 1400 chars):\n   ", by_clean[:1400])
    by_ep = parse_eprint_search("eprint_search_yee.html")
    print(f"  ePrint entries: {len(by_ep)} ->", [(x["id"], x["last_updated"], x["title"][:45]) for x in by_ep[:8]])
    out["bennet_yee"] = {"links": by_links[:30], "text_excerpt": by_clean[:2500], "eprint": by_ep}

    # 6. Daniel R. L. Brown — IETF RFCs + ePrint 2008-2011
    print("\n=== 6. DANIEL R. L. BROWN (IETF RFCs + ePrint 2008-2011) ===")
    rfcs = {}
    for rfc in ["rfc5480", "rfc5753", "rfc5758", "rfc5915"]:
        d = json.load(open(os.path.join(RAW_TS, f"daniel_brown_{rfc}.json")))
        rfcs[rfc] = {
            "title": d.get("title"),
            "time": d.get("time"),
            "authors": d.get("authors"),
            "rev_history": d.get("rev_history", []),
        }
        print(f"  {rfc}: {d.get('title')} | time={d.get('time')} | revs={len(d.get('rev_history', []))}")
    br_ep = parse_eprint_search("eprint_search_brown.html")
    br_08_11 = [x for x in br_ep if 2008 <= x["year"] <= 2011 and "brown" in x["authors"].lower()]
    print(f"  ePrint 2008-2011 by Daniel Brown: {len(br_08_11)}")
    for x in br_08_11:
        print(f"    {x['id']} (upd {x['last_updated']}) | {x['authors']} | {x['title'][:65]}")
    out["daniel_brown"] = {"rfcs": rfcs, "eprint_2008_2011": br_08_11, "eprint_total": len(br_ep)}

    # 7. Moses Liskov & Niels Ferguson & Andrei Serjantov — ePrint + PETS 2009/2010
    print("\n=== 7. MOSES LISKOV / NIELS FERGUSON / ANDREI SERJANTOV (ePrint & PETS) ===")
    for name, fn in [("moses_liskov", "eprint_search_liskov.html"), ("niels_ferguson", "eprint_search_ferguson.html"), ("andrei_serjantov", "eprint_search_serjantov.html")]:
        ep = parse_eprint_search(fn)
        ep_08_11 = [x for x in ep if 2008 <= x["year"] <= 2011]
        print(f"  {name}: total ePrint={len(ep)} | 2008-2011={len(ep_08_11)}")
        for x in ep[:10]:
            print(f"    {x['id']} (upd {x['last_updated']}) | {x['authors']} | {x['title'][:60]}")
        out[name] = {"eprint_all": ep, "eprint_2008_2011": ep_08_11}

    for fn in ["serjantov_pets2009.html", "serjantov_pets2010.html"]:
        txt = clean(open(os.path.join(RAW_TS, fn), errors="ignore").read())
        print(f"  {fn}: {txt[:420]}")
        out["andrei_serjantov"][fn] = txt[:800]

    with open(os.path.join(DATA_DIR, "tier_s_forensic_audit.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("\nSaved data/tier_s_forensic_audit.json")


if __name__ == "__main__":
    analyze()
