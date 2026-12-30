#!/usr/bin/env python3
"""
Deep Forensic Analysis for Group 1B #1: Michael J. Wiener
Analyzes:
  1. RDAP domain registration of michaeljamesonmoney.com
  2. ALL Blogger posts (2008-2011 + Bitcoin/crypto posts) — exact timestamps, posting cadence on Satoshi milestone dates,
     double-space ratio, British/Canadian vs American spelling, typo precision, cannot vs can not, punctuation.
  3. ALL Blogger comments (2008-2011) — REAL-TIME circadian UTC hour distribution for Michael James's own replies!
  4. Raw PDF metadata (Creator, Producer, CreationDate, ModDate) of eprint_2003_186.pdf, eprint_2005_318.pdf, eprint_2019_298.pdf.
"""
import html
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone

RAW_DIR = "/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_wiener_deep"


def strip_html(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</p>|</div>|</li>|</h\d>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return s


def inspect_rdap():
    p = os.path.join(RAW_DIR, "rdap_michaeljamesonmoney.json")
    if not os.path.exists(p):
        print("RDAP missing")
        return
    d = json.load(open(p))
    print("=== RDAP: michaeljamesonmoney.com ===")
    for ev in d.get("events", []):
        print(" ", ev.get("eventAction"), "->", ev.get("eventDate"))
    for ent in d.get("entities", []):
        roles = ent.get("roles", [])
        vcard = ent.get("vcardArray", [None, []])[1]
        fn = [x[3] for x in vcard if x[0] == "fn"]
        print("  Entity:", roles, fn)
    ns = [x.get("ldhName") for x in d.get("nameservers", [])]
    print("  Nameservers:", ns)


def inspect_pdf_meta():
    print("\n=== PDF RAW METADATA ===")
    for fn in ["eprint_2003_186.pdf", "eprint_2005_318.pdf", "eprint_2019_298.pdf"]:
        p = os.path.join(RAW_DIR, fn)
        if not os.path.exists(p):
            print(f"  {fn}: MISSING")
            continue
        data = open(p, "rb").read()
        print(f"  --- {fn} ({len(data):,} bytes) ---")
        for key in [b"Creator", b"Producer", b"CreationDate", b"ModDate", b"Author", b"Title", b"PTEX.Fullbanner"]:
            ms = re.findall(rb"/" + key + rb"\s*\(([^)]{1,200})\)", data)
            if ms:
                vals = [m.decode("latin1", errors="replace") for m in ms[:2]]
                print(f"    /{key.decode()}: {vals}")
        # Also check XMP tags
        for tag in [b"xmp:CreatorTool", b"pdf:Producer", b"xmp:CreateDate", b"xmp:ModifyDate"]:
            ms = re.findall(rb"<" + tag + rb">([^<]{1,200})</" + tag + rb">", data)
            if ms:
                print(f"    <{tag.decode()}>: {[m.decode('utf-8','replace') for m in ms[:2]]}")


def analyze_blog_posts():
    posts = {}
    for fn in ["blog_feed_2008.json", "blog_feed_2009_2011.json", "blog_feed_bitcoin.json", "blog_feed_bitcoin_lower.json"]:
        p = os.path.join(RAW_DIR, fn)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p))
        except Exception as e:
            print(f"  [ERR] {fn}: {e}")
            continue
        for ent in d.get("feed", {}).get("entry", []):
            pid = ent.get("id", {}).get("$t", "")
            posts[pid] = ent

    print(f"\n=== BLOG POSTS LOADED: {len(posts)} unique entries ===")
    all_text = []
    dates_2008_2011 = []
    bitcoin_posts = []
    satoshi_dates = {
        "2008-10-31": "Bitcoin whitepaper release",
        "2008-11-01": "Whitepaper follow-up",
        "2008-11-02": "Whitepaper replies",
        "2009-01-03": "Genesis block",
        "2009-01-08": "v0.1 release announcement",
        "2009-01-09": "v0.1 running",
        "2010-12-12": "Satoshi last forum post",
        "2011-04-23": "Satoshi 'moved on' email",
    }
    by_month = Counter()
    double_sp = 0
    single_sp = 0
    cannot_1 = 0
    cannot_2 = 0
    uk_hits = Counter()
    us_hits = Counter()

    UK_WORDS = ["behaviour", "colour", "favour", "honour", "labour", "neighbour", "humour", "rumour",
                "defence", "licence", "offence", "centre", "metre", "theatre", "cheque", "cheques",
                "analyse", "organise", "realise", "recognise", "minimise", "maximise", "optimise",
                "cancelled", "travelling", "modelling", "labelled", "totalling", "grey", "whilst", "amongst"]
    US_WORDS = ["behavior", "color", "favor", "honor", "labor", "neighbor", "humor", "rumor",
                "defense", "license", "offense", "center", "meter", "theater", "check", "checks",
                "analyze", "organize", "realize", "recognize", "minimize", "maximize", "optimize",
                "canceled", "traveling", "modeling", "labeled", "totaling", "gray", "program", "programs"]

    for pid, ent in posts.items():
        title = ent.get("title", {}).get("$t", "")
        pub = ent.get("published", {}).get("$t", "")
        raw_html = ent.get("content", {}).get("$t", "") or ent.get("summary", {}).get("$t", "")
        txt = strip_html(raw_html)
        all_text.append(txt)

        if pub[:4] in ("2008", "2009", "2010", "2011"):
            dates_2008_2011.append((pub, title))
            by_month[pub[:7]] += 1

        if re.search(r"\b(bitcoin|satoshi|nakamoto|cryptocurrenc|blockchain|cryptograph)\b", title + " " + txt, re.I):
            bitcoin_posts.append((pub[:10], title, txt[:500].replace("\n", " ")))

        # Double space check on raw html (preserve &nbsp; and spaces after sentence periods)
        raw_for_sp = re.sub(r"<[^>]+>", "", raw_html)
        raw_for_sp = raw_for_sp.replace("&nbsp;", " ").replace("\xa0", " ")
        for m in re.finditer(r"[a-z]{2,}\.( {1,3})[A-Z]", raw_for_sp):
            if len(m.group(1)) >= 2:
                double_sp += 1
            else:
                single_sp += 1

        cannot_1 += len(re.findall(r"\bcannot\b", txt, re.I))
        cannot_2 += len(re.findall(r"\bcan not\b", txt, re.I))
        low = txt.lower()
        for w in UK_WORDS:
            c = len(re.findall(r"\b" + w + r"\b", low))
            if c:
                uk_hits[w] += c
        for w in US_WORDS:
            c = len(re.findall(r"\b" + w + r"\b", low))
            if c:
                us_hits[w] += c

    print("  Monthly post counts (2008-01 to 2011-05):")
    for ym in sorted(by_month):
        print(f"    {ym}: {by_month[ym]}")

    print("\n  Posts around Satoshi milestone dates (+/- 2 days):")
    for pub, title in sorted(dates_2008_2011):
        dstr = pub[:10]
        if any(dstr.startswith(x[:8]) for x in ["2008-10-2", "2008-10-3", "2008-11-0", "2009-01-0", "2009-01-1", "2010-12-1", "2011-04-2"]):
            if dstr in ("2008-10-29","2008-10-30","2008-10-31","2008-11-01","2008-11-02","2008-11-03",
                        "2009-01-02","2009-01-03","2009-01-04","2009-01-08","2009-01-09","2009-01-10",
                        "2010-12-11","2010-12-12","2010-12-13","2011-04-22","2011-04-23","2011-04-24"):
                print(f"    {pub} | {title}")

    print(f"\n  Stylometrics across {len(posts)} posts:")
    tot_sp = double_sp + single_sp
    print(f"    Sentence-end double-space: {double_sp}/{tot_sp} ({100*double_sp/tot_sp:.1f}%)" if tot_sp else "    No spaces")
    print(f"    cannot vs 'can not': cannot={cannot_1}, can not={cannot_2}")
    print(f"    UK/CA spellings: {dict(uk_hits.most_common(20))}")
    print(f"    US spellings:    {dict(us_hits.most_common(20))}")

    print(f"\n  Bitcoin / Satoshi / Cryptography posts found ({len(bitcoin_posts)}):")
    for dt, title, snip in sorted(bitcoin_posts):
        print(f"    [{dt}] {title}\n      -> {snip[:320]}...")


def analyze_comments():
    p = os.path.join(RAW_DIR, "blog_comments_2008_2011.json")
    if not os.path.exists(p):
        print("\nComments feed missing")
        return
    d = json.load(open(p))
    entries = d.get("feed", {}).get("entry", [])
    print(f"\n=== BLOG COMMENTS (2008-2011): {len(entries)} total ===")
    authors = Counter()
    mj_hours_utc = Counter()
    mj_hours_local = Counter()
    mj_comments = []
    for ent in entries:
        auth = ent.get("author", [{}])[0].get("name", {}).get("$t", "?")
        authors[auth] += 1
        if "michael james" in auth.lower() or "michael wiener" in auth.lower():
            pub = ent.get("published", {}).get("$t", "")
            # parse ISO8601
            dt = datetime.fromisoformat(pub)
            dt_utc = dt.astimezone(timezone.utc)
            mj_hours_utc[dt_utc.hour] += 1
            mj_hours_local[dt.hour] += 1
            mj_comments.append((pub, dt_utc.hour, strip_html(ent.get("content", {}).get("$t", ""))[:120]))

    print("  Top comment authors:", authors.most_common(8))
    print(f"  Michael James's OWN real-time comment replies: {len(mj_comments)}")
    if mj_comments:
        print("  UTC Hour Distribution (00-23 UTC):")
        for h in range(24):
            bar = "#" * mj_hours_utc[h]
            print(f"    {h:02d}:00 UTC: {mj_hours_utc[h]:3d} {bar}")
        satoshi_sleep = sum(mj_hours_utc[h] for h in range(5, 11))
        print(f"  In Satoshi sleep trough (05:00-10:59 UTC): {satoshi_sleep}/{len(mj_comments)} ({100*satoshi_sleep/len(mj_comments):.1f}%)")
        print("  Local (Ottawa) Hour Distribution (00-23):")
        for h in range(24):
            if mj_hours_local[h]:
                print(f"    {h:02d}:00 local: {mj_hours_local[h]:3d}")


if __name__ == "__main__":
    inspect_rdap()
    inspect_pdf_meta()
    analyze_blog_posts()
    analyze_comments()
