#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Take derived/author_stats.csv (from stylometry.py) + derived/metzdowd_satoshi_baseline.json
and produce:
  derived/population_distribution.json   -- how discriminative is each feature in this population
  derived/ranking_ge20000w.csv           -- profile-proximity ranking, words >= 20000
  derived/ranking_ge5000w.csv            -- words >= 5000
  derived/ranking_all.csv                -- everything with words >= 1000
  derived/keyword_authors.csv            -- authors who used the term set
  derived/watchlist.csv                  -- named authors of interest, fact table

The "proximity" number is a heuristic blend of six text features measured on the
Satoshi metzdowd corpus with the SAME scanner. It is NOT an identity score.
"""
import os
import re
import csv
import json
import math

BASE = os.path.dirname(os.path.abspath(__file__))
DERIVED = os.path.join(BASE, "derived")

# ---- Satoshi baseline, measured by baseline_satoshi.py with identical definitions
BASE_DS = 0.9772      # double-space rate at sentence boundaries
BASE_EM = 0.0         # em dash per 10k words
BASE_SL = 19.52       # mean sentence length (words)
BASE_I = 0.7143       # I / (I + we/our/us)
BASE_AB = 15.67       # contractions per 1000 words
BASE_EMAIL = 1.0      # share of "e-mail" vs "email"

WEIGHTS = {
    "double_space": 0.30,
    "emdash": 0.15,
    "email_style": 0.15,
    "sent_len": 0.15,
    "first_person": 0.15,
    "contraction": 0.10,
}


def clip01(x):
    return max(0.0, min(1.0, x))


def sub_ds(r):
    if r is None:
        return None, "no_boundaries"
    return clip01(1.0 - abs(r - BASE_DS) / BASE_DS), ""


def sub_em(r):
    if r is None:
        return None, "no_words"
    return clip01(1.0 - r / 2.0), ""


def sub_email(r):
    if r is None:
        return None, "no_e_or_email_token"
    return clip01(r), ""


def sub_sl(r):
    if r is None:
        return None, "no_sentences"
    return clip01(1.0 - abs(r - BASE_SL) / BASE_SL), ""


def sub_i(r):
    if r is None:
        return None, "no_pronouns"
    return clip01(1.0 - abs(r - BASE_I) / BASE_I), ""


def sub_ab(r):
    if r is None:
        return None, "no_words"
    return clip01(1.0 - abs(r - BASE_AB) / BASE_AB), ""


COMPONENTS = [
    ("double_space", "double_space_rate", sub_ds),
    ("emdash", "emdash_per_10k", sub_em),
    ("email_style", "email_hyphen_share", sub_email),
    ("sent_len", "avg_sent_len", sub_sl),
    ("first_person", "I_share", sub_i),
    ("contraction", "abbrev_per_1000", sub_ab),
]


def fnum(x):
    if x is None or x == "":
        return None
    try:
        return float(x)
    except ValueError:
        return None


def load_rows():
    path = os.path.join(DERIVED, "author_stats.csv")
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            for k in list(r.keys()):
                if k in ("addr", "best_name"):
                    continue
                if r[k] in ("True", "False"):
                    r[k] = (r[k] == "True")
                else:
                    r[k] = fnum(r[k])
            rows.append(r)
    return rows


def score_row(r):
    parts = {}
    total_w = 0.0
    total = 0.0
    missing = []
    for name, field, fn in COMPONENTS:
        val = fn(r.get(field))
        s, note = val
        if s is None:
            missing.append(note)
            parts[name] = None
            continue
        w = WEIGHTS[name]
        total += s * w
        total_w += w
        parts[name] = round(s, 4)
    prox = round(total / total_w, 4) if total_w else None
    return prox, parts, missing


def percentile(sorted_vals, p):
    if not sorted_vals:
        return None
    k = (len(sorted_vals) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def main():
    rows = load_rows()
    print("rows:", len(rows))

    # ---------------------------------------------------------- population distribution
    fields = ["double_space_rate", "emdash_per_10k", "email_hyphen_share",
              "avg_sent_len", "I_share", "abbrev_per_1000", "median_sent_len"]
    pop = {}
    for f in fields:
        vals = [r[f] for r in rows if r.get(f) is not None and (r.get("sent_boundaries") or 0) >= 30]
        vals.sort()
        if not vals:
            continue
        n = len(vals)
        pop[f] = {
            "n_authors": n,
            "min": round(vals[0], 4),
            "p10": round(percentile(vals, .10), 4),
            "p25": round(percentile(vals, .25), 4),
            "p50": round(percentile(vals, .50), 4),
            "p75": round(percentile(vals, .75), 4),
            "p90": round(percentile(vals, .90), 4),
            "p99": round(percentile(vals, .99), 4),
            "max": round(vals[-1], 4),
            "mean": round(sum(vals) / n, 4),
        }
    # how common is the Satoshi signature in this population?
    ds_vals = [r["double_space_rate"] for r in rows
               if r.get("double_space_rate") is not None and (r.get("sent_boundaries") or 0) >= 30]
    em_vals = [r["emdash_per_10k"] for r in rows if r.get("emdash_per_10k") is not None and (r.get("words") or 0) >= 1000]
    i_vals = [r["I_share"] for r in rows if r.get("I_share") is not None and (r.get("words") or 0) >= 1000]
    eml_vals = [r["email_hyphen_share"] for r in rows if r.get("email_hyphen_share") is not None and (r.get("words") or 0) >= 1000]
    pop["discriminativeness"] = {
        "ds_ge_0.90": round(sum(1 for v in ds_vals if v >= .90) / len(ds_vals), 4),
        "ds_ge_0.95": round(sum(1 for v in ds_vals if v >= .95) / len(ds_vals), 4),
        "ds_ge_0.977": round(sum(1 for v in ds_vals if v >= BASE_DS) / len(ds_vals), 4),
        "ds_le_0.50": round(sum(1 for v in ds_vals if v <= .50) / len(ds_vals), 4),
        "emdash_zero": round(sum(1 for v in em_vals if v == 0) / len(em_vals), 4),
        "email_hyphen_only": round(sum(1 for v in eml_vals if v == 1.0) / len(eml_vals), 4),
        "email_plain_only": round(sum(1 for v in eml_vals if v == 0.0) / len(eml_vals), 4),
        "I_share_0.6_0.8": round(sum(1 for v in i_vals if .6 <= v <= .8) / len(i_vals), 4),
        "ds_n": len(ds_vals),
        "emdash_n": len(em_vals),
        "I_n": len(i_vals),
        "email_n": len(eml_vals),
    }
    with open(os.path.join(DERIVED, "population_distribution.json"), "w", encoding="utf-8") as fh:
        json.dump(pop, fh, indent=1, ensure_ascii=False)
    print(json.dumps(pop["discriminativeness"], indent=1))

    # ---------------------------------------------------------- scoring
    for r in rows:
        prox, parts, missing = score_row(r)
        r["proximity"] = prox
        r["prox_double_space"] = parts["double_space"]
        r["prox_emdash"] = parts["emdash"]
        r["prox_email_style"] = parts["email_style"]
        r["prox_sent_len"] = parts["sent_len"]
        r["prox_first_person"] = parts["first_person"]
        r["prox_contraction"] = parts["contraction"]
        r["prox_missing"] = ";".join(missing)

    out_fields = [
        "addr", "best_name", "messages", "words", "sent_boundaries", "sent_double",
        "double_space_rate", "avg_sent_len", "median_sent_len", "em_dash", "emdash_per_10k",
        "double_hyphen_sp", "ellipsis_dots", "email_hyphen", "email_plain", "email_hyphen_share",
        "I", "we_our_us", "I_share", "abbrev_per_1000",
        "proximity", "prox_double_space", "prox_emdash", "prox_email_style",
        "prox_sent_len", "prox_first_person", "prox_contraction", "prox_missing",
        "in_cypherpunks", "in_hashcash", "words_cypherpunks", "words_hashcash",
        "kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp",
        "kw_p2p", "kw_bitcoin", "kw_digicash", "kw_money", "kw_trust",
    ]

    def write_ranked(name, min_words, min_bounds=100):
        sel = [r for r in rows if (r.get("words") or 0) >= min_words
               and (r.get("sent_boundaries") or 0) >= min_bounds
               and r.get("proximity") is not None]
        sel.sort(key=lambda r: -r["proximity"])
        with open(os.path.join(DERIVED, name), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=out_fields, extrasaction="ignore")
            w.writeheader()
            for r in sel:
                w.writerow(r)
        print(f"{name}: {len(sel)} authors")
        return sel

    top20k = write_ranked("ranking_ge20000w.csv", 20000)
    top5k = write_ranked("ranking_ge5000w.csv", 5000)
    topall = write_ranked("ranking_all_ge1000w.csv", 1000)

    for label, sel in (("words>=20000", top20k), ("words>=5000", top5k)):
        print(f"\n=== TOP 25 proximity ({label}) ===")
        for r in sel[:25]:
            print(f"  {r['proximity']:.4f}  {r['best_name'][:34]:34s} {r['words']:>9.0f}w "
                  f"ds={r['double_space_rate']} em={r['em_dash']} "
                  f"eml={r['email_hyphen_share']} sl={r['avg_sent_len']} "
                  f"Ish={r['I_share']} ab={r['abbrev_per_1000']}")

    # ---------------------------------------------------------- keywords
    kwfields = ["kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp",
                "kw_p2p", "kw_bitcoin", "kw_digicash"]
    kwrows = []
    for r in rows:
        tot = sum((r.get(k) or 0) for k in kwfields)
        if tot > 0:
            kwrows.append({
                "addr": r["addr"], "best_name": r["best_name"], "messages": r["messages"],
                "words": r["words"],
                **{k: (r.get(k) or 0) for k in kwfields},
                "kw_total": tot,
                "in_cypherpunks": r["in_cypherpunks"], "in_hashcash": r["in_hashcash"],
            })
    kwrows.sort(key=lambda x: -x["kw_total"])
    with open(os.path.join(DERIVED, "keyword_authors.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(kwrows[0].keys()))
        w.writeheader()
        for x in kwrows[:800]:
            w.writerow(x)
    print(f"\nkeyword_authors: {len(kwrows)} authors with >=1 target term")
    for x in kwrows[:20]:
        print(f"  {int(x['kw_total']):5d}  {x['best_name'][:32]:32s} hc={int(x['kw_hashcash'])} bm={int(x['kw_bmoney'])} "
              f"bg={int(x['kw_bitgold'])} ec={int(x['kw_ecash'])} ts={int(x['kw_timestamp'])} p2p={int(x['kw_p2p'])} bc={int(x['kw_bitcoin'])}")

    # corpus-level keyword totals
    kwtot = {k: int(sum((r.get(k) or 0) for r in rows)) for k in kwfields + ["kw_chaum", "kw_weidai", "kw_adam_back", "kw_double_spend"]}
    with open(os.path.join(DERIVED, "keyword_totals.json"), "w", encoding="utf-8") as fh:
        json.dump(kwtot, fh, indent=1)
    print("\nkeyword totals:", json.dumps(kwtot))

    # ---------------------------------------------------------- watchlist
    WATCH = [
        ("Adam Back", ["adam@cypherspace", "adam back", "adam (hashcash", "cypherspace"]),
        ("Wei Dai", ["weidai", "wei dai"]),
        ("Hal Finney", ["hal finney", "hfinney"]),
        ("Nick Szabo", ["nick szabo", "szabo"]),
        ("Timothy C. May", ["tcmay", "tim may", "timothy may"]),
        ("Eric Hughes", ["eric hughes", "hughes@toad"]),
        ("John Gilmore", ["john gilmore", "gnu@toad"]),
        ("Perry Metzger", ["perry", "metzger"]),
        ("Eric Messick", ["eric messick", "messick"]),
        ("Len Sassaman", ["sassaman", "rabbit"]),
        ("Zooko", ["zooko"]),
        ("Bram Cohen", ["bram cohen", "bram@"]),
        ("Ian Goldberg", ["ian goldberg", "iang@"]),
        ("Bruce Schneier", ["schneier"]),
        ("Phil Zimmermann", ["zimmermann"]),
        ("David Chaum", ["chaum"]),
        ("John Kelsey", ["kelsey"]),
        ("Theodore Ts'o", ["tytso"]),
        ("Matt Blaze", ["matt blaze", "mab@"]),
        ("Sameer Parekh", ["sameer"]),
        ("Raph Levien", ["raph levien", "raph@"]),
        ("Lucky Green", ["lucky green", "shamrock"]),
        ("Ray Dillinger", ["dillinger", "bear"]),
        ("jya", ["jya", "john young"]),
        ("Duncan Frissell", ["frissell"]),
        ("Jim McCoy", ["mccoy"]),
        ("Mike Sherwood", ["sherwood"]),
        ("Sandy Sandfort", ["sandfort"]),
        ("Doug Barnes", ["doug barnes", "dbarnes"]),
        ("Bill Stewart", ["bill stewart", "stewart@"]),
    ]
    wl = []
    for label, pats in WATCH:
        hits = []
        for r in rows:
            hay = (r["addr"] or "") + " " + (r["best_name"] or "").lower()
            if any(p in hay for p in pats):
                hits.append(r)
        if not hits:
            wl.append({"watch": label, "matched": 0})
            continue
        hits.sort(key=lambda r: -(r.get("words") or 0))
        for r in hits[:6]:
            wl.append({
                "watch": label, "matched": 1, "addr": r["addr"], "best_name": r["best_name"],
                "messages": r["messages"], "words": r["words"],
                "double_space_rate": r["double_space_rate"], "em_dash": r["em_dash"],
                "email_hyphen_share": r["email_hyphen_share"], "avg_sent_len": r["avg_sent_len"],
                "I_share": r["I_share"], "abbrev_per_1000": r["abbrev_per_1000"],
                "proximity": r["proximity"],
                "kw_hashcash": r["kw_hashcash"], "kw_bmoney": r["kw_bmoney"],
                "kw_bitgold": r["kw_bitgold"], "kw_ecash": r["kw_ecash"],
                "kw_timestamp": r["kw_timestamp"], "kw_p2p": r["kw_p2p"],
                "kw_bitcoin": r["kw_bitcoin"],
            })
    keys = ["watch", "matched", "addr", "best_name", "messages", "words", "double_space_rate",
            "em_dash", "email_hyphen_share", "avg_sent_len", "I_share", "abbrev_per_1000",
            "proximity", "kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp",
            "kw_p2p", "kw_bitcoin"]
    with open(os.path.join(DERIVED, "watchlist.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        for x in wl:
            w.writerow(x)
    print(f"watchlist rows: {len(wl)}")

    # ---------------------------------------------------------- strict signature intersection
    # Hard criteria taken from satoshi-profile.md, restricted to features that are
    # actually RARE in this 1992-1998 population (em dash is 0 for everybody -> dropped).
    strict = []
    for r in rows:
        if (r.get("words") or 0) < 5000:
            continue
        ds = r.get("double_space_rate")
        em = r.get("em_dash") or 0
        share = r.get("email_hyphen_share")
        ish = r.get("I_share")
        if ds is None or ish is None:
            continue
        if ds >= 0.95 and em == 0 and share == 1.0 and 0.60 <= ish <= 0.85:
            strict.append(r)
    strict.sort(key=lambda r: -r["words"])
    with open(os.path.join(DERIVED, "strict_signature_authors.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=out_fields, extrasaction="ignore")
        w.writeheader()
        for r in strict:
            w.writerow(r)
    print(f"\nstrict-signature authors (ds>=0.95 & em=0 & all-e-mail & I_share .60-.85 & words>=5000): {len(strict)}")
    for r in strict[:40]:
        print(f"  {r['best_name'][:32]:32s} {int(r['words']):>8d}w  ds={r['double_space_rate']} "
              f"eml={r['email_hyphen_share']} Ish={r['I_share']} sl={r['avg_sent_len']} prox={r['proximity']:.4f}")

    # ---------------------------------------------------------- name-merged aggregation
    # one person often posts from several addresses: merge by normalized display name
    # and recompute rates from summed COUNTS (not averaged rates).
    def norm_name(n):
        return re.sub(r"[^a-z0-9]+", " ", (n or "").lower()).strip()

    groups = {}
    for r in rows:
        key = norm_name(r["best_name"])
        if not key:
            key = "addr:" + r["addr"]
        groups.setdefault(key, []).append(r)

    def merge(crit):
        words = sum(g.get("words") or 0 for g in crit)
        sb = sum(g.get("sent_boundaries") or 0 for g in crit)
        sd = sum(g.get("sent_double") or 0 for g in crit)
        sents = sum(g.get("sentences") or 0 for g in crit)
        emd = sum(g.get("em_dash") or 0 for g in crit)
        dh = sum(g.get("email_hyphen") or 0 for g in crit)
        dp = sum(g.get("email_plain") or 0 for g in crit)
        I = sum(g.get("I") or 0 for g in crit)
        we = sum(g.get("we_our_us") or 0 for g in crit)
        contr = sum(g.get("contractions") or 0 for g in crit)
        msgs = sum(g.get("messages") or 0 for g in crit)
        best = max(crit, key=lambda g: g.get("words") or 0)
        m = {
            "best_name": best["best_name"], "addr": best["addr"],
            "addrs": len({g["addr"] for g in crit}),
            "messages": msgs, "words": words, "sent_boundaries": sb,
            "double_space_rate": round(sd / sb, 4) if sb else None,
            "em_dash": emd,
            "emdash_per_10k": round(emd * 10000.0 / words, 2) if words else None,
            "avg_sent_len": round(words / sents, 2) if sents else None,
            "email_hyphen": dh, "email_plain": dp,
            "email_hyphen_share": round(dh / (dh + dp), 4) if (dh + dp) else None,
            "I": I, "we_our_us": we,
            "I_share": round(I / (I + we), 4) if (I + we) else None,
            "abbrev_per_1000": round(contr * 1000.0 / words, 2) if words else None,
        }
        prox, parts, _ = score_row(m)
        m["proximity"] = prox
        for n_, f_, _fn in COMPONENTS:
            m["prox_" + n_] = parts[n_]
        m["kw_hashcash"] = sum(g.get("kw_hashcash") or 0 for g in crit)
        m["kw_bmoney"] = sum(g.get("kw_bmoney") or 0 for g in crit)
        m["kw_bitgold"] = sum(g.get("kw_bitgold") or 0 for g in crit)
        m["kw_ecash"] = sum(g.get("kw_ecash") or 0 for g in crit)
        m["kw_timestamp"] = sum(g.get("kw_timestamp") or 0 for g in crit)
        m["kw_p2p"] = sum(g.get("kw_p2p") or 0 for g in crit)
        m["kw_bitcoin"] = sum(g.get("kw_bitcoin") or 0 for g in crit)
        return m

    merged = [merge(v) for v in groups.values()]
    merged = [m for m in merged if (m["words"] or 0) >= 5000
              and (m["sent_boundaries"] or 0) >= 100 and m["proximity"] is not None]
    merged.sort(key=lambda m: -m["proximity"])
    mf = ["best_name", "addr", "addrs", "messages", "words", "sent_boundaries",
          "double_space_rate", "avg_sent_len", "em_dash", "emdash_per_10k",
          "email_hyphen", "email_plain", "email_hyphen_share", "I", "we_our_us",
          "I_share", "abbrev_per_1000", "proximity", "prox_double_space", "prox_emdash",
          "prox_email_style", "prox_sent_len", "prox_first_person", "prox_contraction",
          "kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp",
          "kw_p2p", "kw_bitcoin"]
    with open(os.path.join(DERIVED, "ranking_name_merged_ge5000w.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=mf, extrasaction="ignore")
        w.writeheader()
        for m in merged:
            w.writerow(m)
    print(f"\nname-merged ranking (words>=5000): {len(merged)} people")
    for m in merged[:30]:
        print(f"  {m['proximity']:.4f}  {(m['best_name'] or '')[:30]:30s} {int(m['words']):>8d}w "
              f"addrs={m['addrs']} ds={m['double_space_rate']} eml={m['email_hyphen_share']} "
              f"Ish={m['I_share']} sl={m['avg_sent_len']} ab={m['abbrev_per_1000']}")

    # ---------------------------------------------------------- percentile per feature
    pops = {}
    for f in ("double_space_rate", "avg_sent_len", "I_share", "abbrev_per_1000"):
        vals = sorted([r[f] for r in rows if r.get(f) is not None and (r.get("words") or 0) >= 1000])
        pops[f] = vals

    def pct(f, v):
        vals = pops[f]
        if v is None or not vals:
            return None
        lo = sum(1 for x in vals if x < v)
        return round(lo / len(vals), 4)

    for r in merged:
        r["pct_double_space"] = pct("double_space_rate", r["double_space_rate"])
        r["pct_avg_sent_len"] = pct("avg_sent_len", r["avg_sent_len"])
        r["pct_I_share"] = pct("I_share", r["I_share"])
        r["pct_abbrev"] = pct("abbrev_per_1000", r["abbrev_per_1000"])
    with open(os.path.join(DERIVED, "ranking_name_merged_ge5000w.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=mf + ["pct_double_space", "pct_avg_sent_len",
                                                 "pct_I_share", "pct_abbrev"], extrasaction="ignore")
        w.writeheader()
        for m in merged:
            w.writerow(m)
    print("added percentile columns")


if __name__ == "__main__":
    main()
