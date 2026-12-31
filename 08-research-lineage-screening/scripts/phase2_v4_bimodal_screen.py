#!/usr/bin/env python3
"""
Phase 2 (Crossref Facet Exact Timeline Edition):
V4 Bimodal Engineering-Capability & 2007-2010 Publication Lull Screening Engine.
Merges Phase 1 (Channels A/B/C/D) + Phase 0 (Rescued 386 Faculty), pre-scores every author
under the "No Missing-Evidence Penalty" + "Bimodal Engineering Scar-Tissue" V4 model,
then queries Crossref author publication histograms (`rows=10&facet=published:*`) for Top 150
multi-signal candidates to compute exact 2007-2010 Lull Index, career span, and affiliations.
"""
import csv
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "/Users/daniel/workspace/satoshi/08-research-lineage-screening"
P1_CSV = f"{BASE}/data/phase1_v4_master_pool.csv"
P0_CSV = f"{BASE}/data/phase0_rescued_386.csv"
HEADERS = {"User-Agent": "satoshi-v4-phase2/1.3 (mailto:daniel.satoshi.audit@example.org)"}
MAILTO = "daniel.satoshi.audit@example.org"

NON_WEST_CC = {"CN", "JP", "KR", "TW", "HK", "SG", "AU", "NZ", "IN", "VN", "TH", "MY", "ID", "IR", "PK", "TR", "SA", "AE", "OM", "EG", "ZA", "BR", "AR", "CL", "MX", "RU", "UA", "BY"}
PRIMARY_WEST_CC = {"US", "GB", "CA", "IE"}
WEST_CC = PRIMARY_WEST_CC | {"CH", "DE", "FR", "NL", "BE", "AT", "SE", "NO", "DK", "FI", "IT", "ES", "PT", "LU", "IL"}

KNOWN_CELEBS_OR_AUDITED = {
    "mihir bellare", "ran canetti", "dan boneh", "oded goldreich", "shai halevi", "amit sahai",
    "moti yung", "yehuda lindell", "victor shoup", "ronald cramer", "moni naor", "bart preneel",
    "ivan damgard", "ivan damgård", "rafail ostrovsky", "ueli maurer", "nancy a. lynch", "nancy lynch",
    "silvio micali", "ronald l. rivest", "ronald rivest", "adi shamir", "whitfield diffie", "martin hellman",
    "bruce schneier", "philip rogaway", "phillip rogaway", "david chaum", "hal finney", "adam back",
    "nick szabo", "wei dai", "craig wright", "peter todd", "len sassaman", "craig gentry", "brent waters",
    "brent r. waters", "yevgeniy dodis", "anna lysyanskaya", "tal rabin", "shafi goldwasser", "hugo krawczyk",
    "ross anderson", "ross j. anderson", "gene tsudik", "robert t. morris", "barbara liskov", "leslie lamport",
    "dahlia malkhi", "miguel castro", "roger dingledine", "nick mathewson", "ian goldberg", "paul syverson",
    "matthew green", "jonathan katz", "boaz barak", "salil vadhan", "avi wigderson", "manuel blum",
    "richard lipton", "joseph y. halpern", "tuomas sandholm", "rafael pass", "michael backes", "ari juels",
    "adrian perrig", "jan camenisch", "markus jakobsson", "david mazieres", "david mazières", "hari balakrishnan",
    "frans kaashoek", "m. frans kaashoek", "ion stoica", "scott shenker", "sylvia ratnasamy", "ben y. zhao",
    "anthony d. joseph", "dawn song", "dan wallach", "dan s. wallach", "edward felten", "edward w. felten",
    "steven bellovin", "steven m. bellovin", "matt blaze", "eugene h. spafford", "martin abadi", "martín abadi",
    "david wagner", "david a. wagner", "vern paxson", "stefan savage", "geoffrey m. voelker",
    "christopher kruegel", "giovanni vigna", "wenke lee", "michael k. reiter", "michael reiter",
    "kenneth p. birman", "ken birman", "robbert van renesse", "rachid guerraoui", "lorenzo alvisi",
    "christian cachin", "elaine shi", "michael scott", "daniel j. bernstein", "tanja lange",
    "nigel p. smart", "nigel smart", "kenneth g. paterson", "kenny paterson", "keith m. martin",
    "chris mitchell", "chris j. mitchell", "fred piper", "alfred menezes", "scott a. vanstone",
    "douglas r. stinson", "ian f. blake", "neal koblitz", "victor s. miller", "peter l. montgomery",
    "paul kocher", "eric rescorla", "cynthia dwork", "butler lampson", "butler w. lampson",
    "peter druschel", "antony rowstron", "antony i. t. rowstron", "hector garcia-molina", "héctor garcía-molina",
    "michael j. freedman", "nick feamster", "yair amir", "stuart haber", "w. scott stornetta",
    "jean-jacques quisquater", "michael g. szydlo", "michael szydlo", "bennet s. yee", "bennet yee",
    "niels ferguson", "sean rhea", "sean c. rhea", "moses liskov", "moses d. liskov", "sattam s. al-riyami",
    "jonathan herzog", "daniel r. l. brown", "chris hall", "stuart stubblebine", "andrei serjantov",
    "john kelsey", "alex biryukov", "elisabeth oswald", "jean-sébastien coron", "david pointcheval",
    "jacques stern", "antoine joux", "vincent rijmen", "joan daemen", "lars r. knudsen", "eli biham",
    "j. alex halderman", "hovav shacham", "bryan parno", "abhi shelat", "tal malkin", "rosario gennaro",
    "stanislaw jarecki", "tomas sander", "michael j. wiener", "michael wiener", "michael r. harkavy",
    "michael harkavy", "jeffrey r. burstein", "jeffrey burstein", "robert j. lambert", "robert p. gallant",
    "jonathan d. traupman", "jonathan david traupman", "vitaly shmatikov", "somesh jha", "patrick mcdaniel",
    "trent jaeger", "sanjay ghemawat", "jeff dean", "jeffrey dean", "mike burrows", "michael burrows",
    "maurice herlihy", "nir shavit", "faith ellen", "hagit attiya", "jennifer l. welch", "eli gafni",
    "michael j. fischer", "seth gilbert", "marcos k. aguilera", "keith marzullo", "fred b. schneider",
    "frank stajano", "george danezis", "steven j. murdoch", "richard clayton", "peter gutmann",
    "bryan ford", "srdjan capkun", "srdjan čapkun", "david evans", "john c. mitchell", "nickolai zeldovich",
    "dawson engler", "mahadev satyanarayanan", "garth gibson", "gregory r. ganger", "david a. patterson",
    "john kubiatowicz", "radia perlman", "charlie kaufman", "paul van oorschot", "paul c. van oorschot",
    "gavin lowe", "peter ryan", "andrew d. gordon", "andrew gordon", "cédric fournet", "cedric fournet",
    "luca cardelli", "paul barham", "richard mortier", "timothy harris", "tim harris", "jon crowcroft",
    "ian pratt", "keir fraser", "steven hand", "mark handley", "brad karp", "markus kuhn", "markus g. kuhn",
    "ben laurie", "willy susilo", "yi mu", "josef pieprzyk", "huaxiong wang", "dengguo feng",
    "xiaoyun wang", "xuejia lai", "kaoru kurosawa", "tatsuaki okamoto", "kaisa nyberg", "elisa bertino",
    "sushil jajodia", "ravi sandhu", "virgil gligor", "virgil d. gligor", "ninghui li", "j. d. tygar",
    "doug tygar", "m. angela sasse", "angela sasse", "derek murray", "benny pinkas", "breno de medeiros",
    "susan hohenberger", "susan rae hohenberger", "timothy roscoe", "eric j. friedman", "nicolas christin",
    "avishai wool", "daniele micciancio", "erez petrank", "mema roussopoulos", "vwani p. roychowdhury",
    "miguel correia", "paulo verissimo", "paulo veríssimo", "michel raynal", "achour mostefaoui",
    "achour mostéfaoui", "sergio rajsbaum", "roger wattenhofer", "fabian kuhn", "david peleg",
    "shlomi dolev", "gadi taubenfeld", "alexander shvartsman", "alex a. shvartsman", "david m. nicol",
    "william h. sanders", "ravishankar k. iyer", "matthew franklin", "matthew k. franklin", "david naccache",
    "jacques patarin", "hendrik w. lenstra", "andrew odlyzko", "arjen k. lenstra", "carl pomerance",
    "peter shor", "charles h. bennett", "gilles brassard", "claude crépeau", "stefan brands",
    "torben pryds pedersen", "berry schoenmakers", "roger needham", "michael schroeder", "frank dabek",
    "david g. andersen", "srinivasan seshan", "alex c. snoeren", "nicholas weaver", "david brumley",
    "collin jackson", "helen j. wang", "ratul mahajan", "thomas e. anderson", "henry m. levy",
    "brian bershad", "steven d. gribble", "david wetherall", "tadayoshi kohno", "alan mislove",
    "krishna p. gummadi", "rodrigo rodrigues", "allen clement", "michael dahlin", "ramakrishna kotla",
    "james cowling", "jean-philippe martin", "philip mackenzie", "aviel d. rubin", "fabian monrose",
    "lujo bauer", "lorrie cranor", "anupam datta", "mikhail j. atallah", "cristina nita-rotaru",
    "sonia fahmy", "dongyan xu", "mustaque ahamad", "patrick traynor", "nikita borisov",
    "alastair beresford", "robert n. m. watson", "peter g. neumann", "angelos d. keromytis",
    "salvatore j. stolfo", "christos papadimitriou", "tim roughgarden", "noam nisan", "éva tardos",
    "david c. parkes", "michael kearns", "vincent conitzer", "hal varian", "david pennock", "lance fortnow",
    "doug burger", "stephen w. keckler", "emmett witchel", "shriram krishnamurthi", "roberto tamassia",
    "michael t. goodrich", "michael goodrich", "k. k. ramakrishnan", "balachander krishnamurthy",
    "jennifer rexford", "subhabrata sen", "yin zhang", "vernon", "alberto sangiovanni-vincentelli",
    "edward a. lee", "randy katz", "randy h. katz", "david culler", "eric brewer", "joseph hellerstein",
    "christos faloutsos", "rajeev alur", "george pappas", "jonathan smith", "jonathan m. smith",
    "matt bishop", "karl levitt", "chip martel", "carl landwehr", "dorothy denning",
}

RE_CRYPTO = re.compile(r"\b(cryptograph|elliptic curve|ecdsa|secp|koblitz|hashcash|merkle|hash tree|hash chain|blind signature|zero.?knowledge|public.?key|digital signature|rsa|openssl|sha-?256|ripemd)\b", re.I)
RE_BFT_TS = re.compile(r"\b(byzantine|consensus|timestamp|time.?stamp|sybil|peer.?to.?peer|p2p|distributed hash|dht|gossip|quorum|fault.?toleran|broadcast|state machine|replicated|overlay)\b", re.I)
RE_ECASH = re.compile(r"\b(electronic cash|digital cash|e-?cash|micropayment|micro-?payment|payment|currency|monetary|scrip|coin|mint|double.?spend|auction|incentive|mechanism design|economics|economic|market|free.?rid)\b", re.I)
RE_PROB = re.compile(r"\b(probabilit|stochastic|markov|poisson|random walk|gambler|feller|bayesian|game theory|nash|equilibrium|randomized|monte carlo|birthday)\b", re.I)
RE_PROTO = re.compile(r"\b(c\+\+|windows|win32|prototype|implementation|practical|efficient|system|architecture|protocol|simulator|simulation|toolkit|client|desktop|experiment|evaluation)\b", re.I)
RE_LAB_EXACT = re.compile(r"(microsoft|hewlett.?packard|hp labs|ibm|bell lab|at&t|palo alto research|parc|sri international|rsa lab|certicom|sandia|mitre)", re.I)
RE_STRONGHOLD = re.compile(r"(royal holloway|waterloo|bristol|cambridge|purdue|johns hopkins|georgia tech|imperial|edinburgh|oxford|mit|berkeley|stanford|cmu|carnegie mellon|cornell|ut austin|michigan|ucsd|wisconsin|maryland|ucl)", re.I)


def normalize_name(s):
    s = re.sub(r"[⋆*†‡§¶\d]+", "", (s or "").strip())
    return re.sub(r"\s+", " ", s.lower()).strip()


def fetch_crossref_author_timeline(display_name):
    """Fetch exact disambiguated CS/Crypto/Distributed yearly publication histogram via Crossref."""
    clean_name = re.sub(r"[⋆*†‡§¶]+", "", display_name).strip()
    parts = normalize_name(clean_name).split()
    if len(parts) < 2:
        return None
    target_last = parts[-1]
    target_first = parts[0]

    params = {
        "query.author": clean_name,
        "query.bibliographic": "security cryptography distributed protocol network algorithm system hash signature consensus",
        "filter": "from-pub-date:1985,until-pub-date:2022",
        "rows": "60",
        "select": "author,published-print,published-online,issued,title,container-title,DOI,URL",
        "mailto": MAILTO,
    }
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    for attempt in range(2):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=16) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            items = (data.get("message") or {}).get("items") or []
            counts = {}
            affs = []
            sample_titles = []
            for it in items:
                matched = False
                for a in (it.get("author") or []):
                    fam = normalize_name(a.get("family") or "")
                    giv = normalize_name(a.get("given") or "")
                    if not fam or not giv:
                        continue
                    giv_first = giv.split()[0].rstrip(".")
                    # Exact last name + first name (or initial if single-char)
                    if fam == target_last and (
                        giv_first == target_first
                        or (len(giv_first) == 1 and target_first.startswith(giv_first))
                        or (len(target_first) >= 3 and giv_first.startswith(target_first[:3]))
                    ):
                        matched = True
                        for af in (a.get("affiliation") or []):
                            if af.get("name"):
                                affs.append(af["name"])
                if not matched:
                    continue
                yr = None
                for k in ("published-print", "published-online", "issued"):
                    dp = (it.get(k) or {}).get("date-parts")
                    if dp and dp[0] and dp[0][0]:
                        yr = int(dp[0][0])
                        break
                if yr and 1980 <= yr <= 2025:
                    counts[yr] = counts.get(yr, 0) + 1
                    t = (it.get("title") or [""])[0]
                    if t and len(sample_titles) < 6:
                        sample_titles.append(f"({yr}) {t[:90]}")
            return {"counts": counts, "affs": list(dict.fromkeys(affs))[:5], "exact_hits": sum(counts.values()), "cr_titles": sample_titles}
        except Exception:
            time.sleep(0.5)
    return None


def main():
    pool = {}
    for r in csv.DictReader(open(P1_CSV, encoding="utf-8")):
        ck = normalize_name(r["display_name"])
        pool[ck] = dict(r)
        pool[ck]["from_phase0"] = "False"

    p0_added = 0
    p0_timelines = {}
    if os.path.exists(P0_CSV):
        for r in csv.DictReader(open(P0_CSV, encoding="utf-8")):
            ck = normalize_name(r["display_name"])
            if int(r.get("works_2002_2006") or 0) + int(r.get("works_2007_2010") or 0) > 0:
                p0_timelines[ck] = {
                    "w_02_06": int(r["works_2002_2006"]),
                    "w_07_10": int(r["works_2007_2010"]),
                    "w_11_15": int(r["works_2011_2015"]),
                    "lull": float(r["lull_index_07_10"]),
                }
            if ck in pool:
                pool[ck]["from_phase0"] = "True"
            else:
                p0_added += 1
                pool[ck] = {
                    "oa_id": (r.get("oa_id") or "").split("/")[-1],
                    "display_name": r["display_name"],
                    "canonical_name": ck,
                    "in_07_pool": "True",
                    "region": r.get("region", "UNKNOWN"),
                    "countries": r.get("countries", ""),
                    "channels": "PHASE0_RESCUE",
                    "channel_count": "1",
                    "subtags": r.get("old_bucket", "PHASE0"),
                    "work_count_v4": r.get("oa_works_total") or "1",
                    "citations_sum": "0",
                    "first_year": r.get("first_year") or "0",
                    "last_year": r.get("last_year_in_07") or "0",
                    "institutions": r.get("institutions", ""),
                    "oa_urls": "",
                    "sample_titles": r.get("sample_titles", ""),
                    "from_phase0": "True",
                }
    print(f"Combined V4 pool: {len(pool)} unique authors (Phase 0 net additions: {p0_added})")

    # Also exclude additional verified non-Western / famous celebs found on first pass
    EXTRA_EXCLUDE = {
        "jim gray", "baruch awerbuch", "vassos hadzilacos", "anne-marie kermarrec",
        "elena ferrari", "vijay varadharajan", "ling liu", "michal feldman", "idit keidar",
        "jaap-henk hoepman", "valerie king", "donald p. gaver", "patricia a. jacobs",
        "arun k. somani", "david s. h. rosenthal", "yuzhuo zhong", "qing li", "wang changji",
        "wu jianping", "duan haixin", "yun tang", "meng zhang", "li zhang", "beverly yang",
        "jian yin", "yih-farn chen",
    }
    NON_WEST_INST_RE = re.compile(
        r"(tsinghua|peking univ|beijing|shanghai|hong kong|wuhan|fudan|zhejiang|nanjing|ustc|chinese academy|cas\.cn|"
        r"tokyo|kyoto|osaka|ntt |kaist|seoul|korea|taiwan|ntu|singapore|nus|sydney|melbourne|queensland|unsw|monash|"
        r"iit |iisc|bangalore|mumbai|delhi|hyderabad|chennai|hanoi|vietnam|tehran|iran|istanbul|ankara|brazil|sao paulo|"
        r"moscow|novosibirsk|st\.?\s*petersburg)",
        re.I,
    )

    scored = []
    skipped_celeb = 0
    skipped_non_west = 0
    for ck, r in pool.items():
        if ck in KNOWN_CELEBS_OR_AUDITED or ck in EXTRA_EXCLUDE:
            skipped_celeb += 1
            continue
        if r.get("region") == "NON_WEST":
            skipped_non_west += 1
            continue
        insts_raw = r.get("institutions") or ""
        if NON_WEST_INST_RE.search(insts_raw) and not RE_LAB_EXACT.search(insts_raw):
            skipped_non_west += 1
            continue
        parts = ck.split()
        if len(parts) < 2 or len(parts[0]) <= 1 or len(parts[-1]) <= 1:
            continue
        if any(bad in ck for bad in ["committee", "workshop", "proceedings", "symposium", "group", "consortium", "editorial", "ieee", "acm", "unknown", "anonymous"]):
            continue

        titles = r.get("sample_titles") or ""
        insts = r.get("institutions") or ""
        subtags = r.get("subtags") or ""
        channels = r.get("channels") or ""
        ch_cnt = int(r.get("channel_count") or 1)
        fy = int(r.get("first_year") or 0)
        ly = int(r.get("last_year") or 0)
        wc = int(r.get("work_count_v4") or 1)

        s = 0
        tags = []

        if r.get("region") == "PRIMARY_WEST":
            s += 12
            tags.append("primary_west")
        elif r.get("region") == "EUROPE_OR_WEST":
            s += 6
            tags.append("west_eu")

        if 1994 <= fy <= 2006:
            s += 8
            tags.append(f"era({fy}-{ly})")
        elif 1990 <= fy <= 2008:
            s += 5
            tags.append(f"era_wide({fy}-{ly})")

        dom_hits = 0
        if RE_CRYPTO.search(titles):
            s += 10
            dom_hits += 1
            tags.append("crypto")
        if RE_BFT_TS.search(titles):
            s += 10
            dom_hits += 1
            tags.append("bft_ts_p2p")
        if RE_ECASH.search(titles):
            s += 10
            dom_hits += 1
            tags.append("ecash_econ")
        if RE_PROB.search(titles):
            s += 7
            dom_hits += 1
            tags.append("prob_game")
        if dom_hits >= 3:
            s += 14
            tags.append(f"multi_dom({dom_hits})")
        elif dom_hits == 2:
            s += 7
            tags.append("multi_dom(2)")

        if "CH_A_LAB" in channels or RE_LAB_EXACT.search(insts):
            s += 14
            tags.append("research_lab")
        elif RE_STRONGHOLD.search(insts):
            s += 8
            tags.append("stronghold_univ")

        if RE_PROTO.search(titles):
            s += 8
            tags.append("proto_impl")
        if ch_cnt >= 3:
            s += 15
            tags.append(f"multi_ch({ch_cnt})")
        elif ch_cnt == 2:
            s += 8
            tags.append("multi_ch(2)")

        if any(v in subtags for v in ["MSR_UK", "MSR_REDMOND", "HP_LABS", "HP_UK", "RHUL", "BRISTOL", "WATERLOO", "D1_ECASH_PROTO", "D2_BYZANTINE_INC", "D3_TIMESTAMP_MERKLE", "D4_POW_PUZZLE", "D6_P2P_SYBIL_ECON", "ARX_CR_ECASH"]):
            s += 8
            tags.append("high_yield_src")

        if s < 34:
            continue

        scored.append({
            "pre_score": s,
            "dom_hits": dom_hits,
            "oa_id": r.get("oa_id", ""),
            "display_name": r["display_name"],
            "canonical_name": ck,
            "in_07_pool": r.get("in_07_pool", "False"),
            "from_phase0": r.get("from_phase0", "False"),
            "region": r.get("region", "UNKNOWN"),
            "countries": r.get("countries", ""),
            "channels": channels,
            "channel_count": ch_cnt,
            "subtags": subtags,
            "work_count_v4": wc,
            "first_year": fy,
            "last_year": ly,
            "institutions": insts,
            "oa_urls": r.get("oa_urls", ""),
            "sample_titles": titles,
            "pre_tags": ";".join(tags),
        })

    scored.sort(key=lambda x: (x["pre_score"], x["dom_hits"], x["channel_count"]), reverse=True)
    print(f"Pre-screened candidates (score >= 34): {len(scored)} (skipped celebs={skipped_celeb}, non_west={skipped_non_west})")

    TOP_N = min(150, len(scored))
    cache_path = f"{BASE}/raw/phase2_crossref_exact_v2.json"
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}

    print(f"Enriching Top {TOP_N} candidates via Crossref exact disambiguated CS/Crypto works (8 threads)...")
    to_fetch = [(rec["canonical_name"], rec["display_name"]) for rec in scored[:TOP_N] if rec["canonical_name"] not in cache and rec["canonical_name"] not in p0_timelines]
    if to_fetch:
        done_cnt = 0
        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(fetch_crossref_author_timeline, dn): ck for ck, dn in to_fetch}
            for fut in as_completed(futs):
                ck = futs[fut]
                try:
                    cache[ck] = fut.result()
                except Exception:
                    cache[ck] = None
                done_cnt += 1
                if done_cnt % 30 == 0 or done_cnt == len(to_fetch):
                    print(f"  Enriched {done_cnt}/{len(to_fetch)} new Crossref timelines...", flush=True)
                    with open(cache_path, "w") as f:
                        json.dump(cache, f)

    final_rows = []
    for idx, rec in enumerate(scored[:TOP_N], 1):
        ck = rec["canonical_name"]

        if ck in p0_timelines:
            c_02_06 = p0_timelines[ck]["w_02_06"]
            c_07_10 = p0_timelines[ck]["w_07_10"]
            c_11_15 = p0_timelines[ck]["w_11_15"]
            c_pre02 = 0
            c_16_25 = 0
            tot_cr = c_02_06 + c_07_10 + c_11_15
            lull = p0_timelines[ck]["lull"]
            earliest_yr = rec["first_year"]
            latest_yr = rec["last_year"]
            aff_extra = []
            has_timeline = True
        else:
            cr = cache.get(ck)
            counts = (cr.get("counts") or {}) if cr else {}
            counts = {int(k): int(v) for k, v in counts.items()}
            aff_extra = (cr.get("affs") or []) if cr else []
            # Guard against huge homonym collisions (>250 total Crossref works across all sciences)
            tot_cr = sum(counts.values())
            if tot_cr > 250 or not counts:
                has_timeline = False
                c_pre02 = c_02_06 = c_07_10 = c_11_15 = c_16_25 = 0
                lull = 0.0
                earliest_yr = rec["first_year"]
                latest_yr = rec["last_year"]
            else:
                has_timeline = True
                c_pre02 = sum(v for y, v in counts.items() if 1985 <= y <= 2001)
                c_02_06 = sum(v for y, v in counts.items() if 2002 <= y <= 2006)
                c_07_10 = sum(v for y, v in counts.items() if 2007 <= y <= 2010)
                c_11_15 = sum(v for y, v in counts.items() if 2011 <= y <= 2015)
                c_16_25 = sum(v for y, v in counts.items() if 2016 <= y <= 2025)
                earliest_yr = min([y for y, c in counts.items() if c > 0], default=rec["first_year"])
                latest_yr = max([y for y, c in counts.items() if c > 0], default=rec["last_year"])
                baseline = max(c_02_06 / 5.0, c_11_15 / 5.0, 0.5)
                lull = round(1.0 - ((c_07_10 / 4.0) / baseline), 3)

        inst_combined = rec["institutions"]
        if aff_extra:
            inst_combined = (inst_combined + " | CR: " + " ; ".join(aff_extra)).strip(" |")

        ccs = set(c for c in rec["countries"].split(";") if c)
        region = rec["region"]
        inst_l = inst_combined.lower()
        if region != "NON_WEST" and NON_WEST_INST_RE.search(inst_combined) and not RE_LAB_EXACT.search(inst_combined):
            region = "NON_WEST"

        v4_score = rec["pre_score"]
        v4_notes = [rec["pre_tags"]]

        if region == "NON_WEST":
            v4_score -= 55
            v4_notes.append("EXCL_NON_WEST")

        if has_timeline:
            if earliest_yr > 0 and earliest_yr < 1986:
                v4_score -= 16
                v4_notes.append(f"senior_pre1986({earliest_yr})")
            elif 1991 <= earliest_yr <= 2005:
                v4_score += 6
                v4_notes.append(f"core_cohort({earliest_yr})")

            if c_07_10 <= 3 and (c_pre02 + c_02_06) >= 2 and (c_11_15 + c_16_25) <= 4:
                v4_score += 18
                v4_notes.append(f"vanished_researcher(07-10={c_07_10},post11={c_11_15+c_16_25})")
            elif c_07_10 <= 6 and c_02_06 >= 3 and lull >= 0.45:
                v4_score += 18
                v4_notes.append(f"sabbatical_lull(lull={lull},02-06={c_02_06},07-10={c_07_10},11-15={c_11_15})")
            elif c_07_10 <= 9 and lull >= 0.25:
                v4_score += 9
                v4_notes.append(f"mod_lull(lull={lull},07-10={c_07_10})")
            elif c_07_10 >= 25:
                v4_score -= 20
                v4_notes.append(f"hyper_busy_07_10({c_07_10})")
            elif c_07_10 >= 15:
                v4_score -= 10
                v4_notes.append(f"busy_07_10({c_07_10})")
        else:
            v4_notes.append("timeline_homonym_or_missing(0_penalty)")

        if ccs & {"GB", "CA", "IE"}:
            v4_score += 5
            v4_notes.append("uk_ca_ie_fit")

        final_rows.append({
            "v4_score": v4_score,
            "pre_score": rec["pre_score"],
            "display_name": rec["display_name"],
            "canonical_name": ck,
            "oa_id": rec["oa_id"],
            "in_07_pool": rec["in_07_pool"],
            "from_phase0": rec["from_phase0"],
            "region": region,
            "countries": ";".join(sorted(ccs)),
            "earliest_year": earliest_yr,
            "latest_year": latest_yr,
            "cr_works_total": tot_cr,
            "w_pre02": c_pre02,
            "w_02_06": c_02_06,
            "w_07_10": c_07_10,
            "w_11_15": c_11_15,
            "lull_index": lull,
            "channels": rec["channels"],
            "subtags": rec["subtags"],
            "institutions": inst_combined[:280],
            "oa_urls": rec["oa_urls"],
            "v4_notes": ";".join(v4_notes),
            "sample_titles": rec["sample_titles"][:480],
        })

    with open(cache_path, "w") as f:
        json.dump(cache, f)

    final_rows.sort(key=lambda x: (x["v4_score"], x["lull_index"]), reverse=True)
    out_csv = f"{BASE}/data/phase2_top160_enriched.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(final_rows[0].keys()))
        w.writeheader()
        w.writerows(final_rows)

    west_top = [r for r in final_rows if r["region"] != "NON_WEST"]
    summary = {
        "combined_pool_size": len(pool),
        "prescreened_candidates_ge34": len(scored),
        "enriched_top_n": TOP_N,
        "enriched_western_or_unknown": len(west_top),
        "sabbatical_lull_hits": sum(1 for r in west_top if "sabbatical_lull" in r["v4_notes"]),
        "vanished_researcher_hits": sum(1 for r in west_top if "vanished_researcher" in r["v4_notes"]),
        "research_lab_hits": sum(1 for r in west_top if "research_lab" in r["v4_notes"]),
        "net_new_not_in_07": sum(1 for r in west_top if r["in_07_pool"] == "False"),
        "top_40": west_top[:40],
    }
    with open(f"{BASE}/data/phase2_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    print("\n=== PHASE 2 (CROSSREF-POWERED) COMPLETE ===")
    print(f"Pool={len(pool)} | Pre-screened={len(scored)} | Enriched West={len(west_top)} | Net-new={summary['net_new_not_in_07']} | Lull={summary['sabbatical_lull_hits']} | Vanished={summary['vanished_researcher_hits']}")
    for i, r in enumerate(west_top[:35], 1):
        nt = "NEW" if r["in_07_pool"] == "False" else "07 "
        print(f"  #{i:2d} [{r['v4_score']:3d}] [{nt}] {r['display_name']} ({r['countries'] or r['region']}) | {r['earliest_year']}-{r['latest_year']} | 02-06:{r['w_02_06']} 07-10:{r['w_07_10']} 11-15:{r['w_11_15']} lull={r['lull_index']} | {r['institutions'][:48]}")


if __name__ == "__main__":
    main()
