#!/usr/bin/env python3
"""Full-pool re-screening of all ~5,669 supply-side candidates under the
'No Penalty for Missing Evidence' (absence of evidence != absence of capability) paradigm.

Splits the rescued pool into 4 non-overlapping high-signal tracks:
  - Track R1: E-Cash / Digital Money / Proof-of-Work / Micropayment Vanishers
  - Track R2: Non-PhD Engineering Degree (M.Eng. / S.B. / M.S.) Vanishers
  - Track R3: Timestamp / Merkle / BFT / P2P / DHT Vanishers
  - Track R4: Elliptic-Curve / Hash / Patent / Putnam Silent-Genius Vanishers

Outputs:
  - 07-supply-side-screening/data/rescreen_no_missing_penalty_full.csv
  - 07-supply-side-screening/data/rescreen_no_missing_penalty_top60.csv
  - 07-supply-side-screening/data/rescreen_no_missing_penalty_summary.json
"""
import csv
import json
import os
import re
from collections import Counter

BASE = "/Users/daniel/workspace/satoshi/07-supply-side-screening/data"

ALREADY_AUDITED_OR_FAMOUS_FACULTY = {
    # 19 full profiles (#01-#19)
    "michael szydlo", "michael gregory szydlo",
    "bennet yee", "bennet s yee",
    "todd parnell", "todd c parnell",
    "moses liskov", "moses d liskov",
    "daniel brown", "daniel r l brown", "daniel r brown",
    "andrei serjantov", "andrei alekseevich serjantov",
    "sean rhea", "sean christopher rhea", "sean c rhea",
    "niels ferguson", "niels t ferguson",
    "jonathan herzog", "jonathan c herzog",
    "jeffrey burstein", "jeffrey robert burstein", "jeff burstein",
    "michael wiener", "michael j wiener", "michael james wiener",
    "michael harkavy", "michael j harkavy",
    "markus stadler", "markus a stadler",
    "kai wei", "k wei",
    "stefano damiano", "stefano d amiano", "stefano d'amiano",
    "prashant puniya",
    "chris hall", "christopher hall",
    "stuart stubblebine", "stuart g stubblebine", "stuart gerald stubblebine",
    "sattam al riyami", "sattam s al riyami", "sattam al-riyami", "sattam s al-riyami",
    # Previously audited in Tier A / Phase 2-4 / Repo
    "ben lynn", "tim deegan", "joe leslie hurd", "joe hurd",
    "garth goodson", "jay wylie", "philippe golle", "michael hamburg",
    "ildar khamitov", "douglas stebila", "david mazieres", "david mazières",
    "robert gallant", "robert lambert", "ian clarke", "zooko wilcox",
    "adam back", "hal finney", "wei dai", "nick szabo", "len sassaman",
    "ian goldberg", "david wagner", "eric young", "bram cohen",
    "yasushi saito", "seth james nielson", "andrew leslie", "ian grigg",
    "james donald", "ray dillinger", "gavin andresen", "martti malmi",
    "mike hearn", "laszlo hanyecz", "jed mccaleb", "kevin hearn",
    "michael stokes", "vincent falco", "jason rohrer", "nir arbel",
    "paul le roux", "craig wright", "peter todd", "mike ingle", "josh cates",
    "john marshall", "jacek sieka", "arvid norberg",
    # Well-known senior career faculty / public research leaders (verified prolific)
    "ian f blake", "ian blake", "cynthia dwork", "erez petrank",
    "marcos k aguilera", "marcos aguilera", "ilya mironov", "eric j friedman",
    "eric friedman", "ralf koetter", "hans arno jacobsen", "ragib hasan",
    "dan boneh", "ronald rivest", "ron rivest", "silvio micali", "shafi goldwasser",
    "ueli maurer", "jan camenisch", "david chaum", "stefan brands",
    "stuart haber", "w scott stornetta", "scott stornetta", "ralph merkle",
    "paul syverson", "roger dingledine", "nick mathewson", "ross anderson",
    "ben laurie", "peter gutmann", "bruce schneier", "john kelsey",
    "philip rogaway", "mihir bellare", "yevgeniy dodis", "craig gentry",
    "zulfikar ramzan", "ari juels", "matt blaze", "joan feigenbaum",
    "martin abadi", "barbara liskov", "nancy lynch", "butler lampson",
    "miguel castro", "rodrigo rodrigues", "robert morris", "frans kaashoek",
    "hari balakrishnan", "david karger", "ion stoica", "scott shenker",
    "john kubiatowicz", "sylvia ratnasamy", "anthony joseph", "doug tygar",
    "j d tygar", "michael reiter", "dahlia malkhi", "lorenzo alvisi",
    "christian cachin", "paul van oorschot", "alfred menezes", "scott vanstone",
    "nigel smart", "kenneth paterson", "chris mitchell", "jean jacques quisquater",
    "bart preneel", "adi shamir", "oded goldreich", "moni naor", "benny pinkas",
    "tal rabin", "hugo krawczyk", "ran canetti", "shai halevi", "gene tsudik",
    "hector garcia molina", "beverly yang", "dan wallach", "edward felten",
    "avi rubin", "aviel rubin", "stephen kent", "clifford neuman",
    "b clifford neuman", "david goldschlag", "mike reiter", "rebecca wright",
    "premkumar devanbu", "prem devanbu", "charles martel", "carl gunter",
    "alan smith", "alan j smith", "yih farn chen", "binh vo",
    "giovanni di crescenzo", "jean sebastien coron", "cecile malinaud",
    "nick katz", "emmanuel kowalski", "jordan ellenberg", "markus michels",
    "jean marc piveteau", "david chudnovsky", "gregory chudnovsky",
    "neal koblitz", "victor miller", "peter montgomery", "helger lipmaa",
    "ahto buldas", "peeter laud", "marten van dijk", "srinivas devadas",
    "nickolai zeldovich", "michael freedman", "david andersen", "petros maniatis",
    "mary baker", "mema roussopoulos", "david rosenthal", "john douceur",
    "paul kocher", "whitfield diffie", "martin hellman", "taher elgamal",
    "don coppersmith", "jacques stern", "david pointcheval", "antoine joux",
    "tanja lange", "daniel bernstein", "d j bernstein", "lars knudsen",
    "vincent rijmen", "joan daemen", "eli biham", "tatsuaki okamoto",
    "kazuo ohta", "masayuki abe", "miyako ohkubo", "toru nakanishi",
    "elaine shi", "dawn song", "adrian perrig", "stefan savage",
    "vern paxson", "geoffrey voelker", "david clark", "karen sollins",
    "jerome saltzer", "david reed", "andrew tanenbaum", "maarten van steen",
    "leslie lamport", "fred schneider", "kenneth birman", "ken birman",
    "robbert van renesse", "emin gun sirer", "gun sirer", "david patterson",
    "randy katz", "john hennessy", "mendel rosenblum", "david cheriton",
    "nick mckeown", "balaji prabhakar", "christos papadimitriou",
    "michael rabin", "richard karp", "manuel blum", "lenore blum",
    "john hopcroft", "robert tarjan", "donald knuth", "andrew yao",
    "leslie valiant", "madhu sudan", "luca trevisan", "salil vadhan",
    "boaz barak", "rafail ostrovsky", "amit sahai", "brent waters",
    "jonathan katz", "yehuda lindell", "tal malkin", "alison bishop",
    "anna lysyanskaya", "susan hohenberger", "matthew green",
    "rosario gennaro", "stanislaw jarecki", "daniel wichs", "vinod vaikuntanathan",
    "chris peikert", "oded regev", "daniele micciancio", "vadim lyubashevsky",
    "alexander russell", "russell impagliazzo", "hovav shacham", "ben adida",
    "josh benaloh", "michael fischer", "seth gilbert", "rachid guerraoui",
    "marko vukolic", "flavio junqueira", "keith marzullo", "peter druschel",
    "antony rowstron", "ben zhao", "anthony d joseph", "christos kozyrakis",
    "dawson engler", "john mitchell", "david dill", "moti yung", "adam young",
    "aggelos kiayias", "yannis tsiounis", "markus jakobsson", "david molnar",
    "david brumley", "nicolas christin", "george danezis", "steven murdoch",
    "richard clayton", "frank stajano", "jon crowcroft", "tim harris",
    "keir fraser", "ian pratt", "steven hand", "andrew warfield", "derek murray",
    "paul barham", "simon crosby", "ian leslie", "derek mcauley",
    "peter ryan", "bill roscoe", "gavin lowe", "cas cremers",
    "srdjan capkun", "keith martin", "sean murphy", "fred piper",
    "simon blackburn", "steven galbraith", "carlos cid", "nicolas courtois",
    "jens groth", "martin albrecht", "david basin", "dennis hofheinz",
    "eike kiltz", "sebastian faust", "stefan dziembowski", "krzysztof pietrzak",
    "ivan damgard", "claudio orlandi", "jesper buus nielsen", "torben pedersen",
    "berry schoenmakers", "ronald cramer", "serge fehr", "arjen lenstra",
    "hendrik lenstra", "peter schwabe", "joan boyar", "rene peralta",
    "pascal paillier", "serge vaudenay", "arjen k lenstra", "bryan ford",
    "jean pierre hubaux", "anne marie kermarrec", "bart de decker",
    "frank piessens", "ingrid verbauwhede", "frederik vercauteren",
    "gilles brassard", "claude crepeau", "charles bennett", "douglas stinson",
    "alfred j menezes", "scott a vanstone", "paul c van oorschot", "david jao",
    "charles rackoff", "stephen cook", "allan borodin", "michael luby",
    "victor shoup", "sanjeev arora", "bernard chazelle", "moses charikar",
    "jennifer rexford", "kai li", "andrew appel", "brian kernighan",
    "robert sedgewick", "peter sarnak", "andrew wiles", "manjul bhargava",
    "terence tao", "noam elkies", "kiran kedlaya", "bjorn poonen",
    "andrew odlyzko", "jeffrey lagarias", "carl pomerance", "richard crandall",
    "hugh williams", "eric bach", "jeffrey shallit", "igor shparlinski",
    "andrew granville", "ken ono", "kristin lauter", "alice silverberg",
    "karl rubin", "joseph silverman", "jill pipher", "jeffrey hoffstein",
    "william stein", "barry mazur", "kenneth ribet", "richard taylor",
    "benedict gross", "john tate", "jean pierre serre",
    "timothy may", "eric hughes", "john gilmore", "phil zimmermann",
    "indranil gupta", "lorenzo alvisi", "gregory ganger", "mike dahlin",
    "david mazières", "peter honeyman", "margo seltzer", "frans kaashoek",
    "robert van renesse", "fabien coelho",  # note: let's check Fabien Coelho via OSINT before excluding!
}
# Keep Fabien Coelho IN the rescue pool so we verify him cleanly!
ALREADY_AUDITED_OR_FAMOUS_FACULTY.discard("fabien coelho")

def norm_key(s):
    s = (s or "").lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def safe_int(v, default=None):
    try:
        return int(float(v))
    except Exception:
        return default

# Filter out obvious biology / medical false positives (e.g. bacterial quorum-sensing)
KW_BIO_NOISE = re.compile(
    r"\b(quorum[- ]sensing|biofilm|streptococcus|staphylococc|agrobacterium|"
    r"plasmid|bacterial|bacteria|genetic competence|saeRS|clinical|patient|"
    r"tumor|cancer|protein|rna|dna sequence|neuron|synaptic|enzyme|gene expression|"
    r"microbial|virulence|pathogen|biomedical|cardiac|liver|lung|cell cycle)\b",
    re.I,
)

KW_ECASH = re.compile(
    r"\b(e-?cash|electronic cash|digital cash|digital money|electronic money|"
    r"micropayment|micro-?payment|micromint|payword|blind signature|double.?spend|"
    r"anonymous payment|untraceable.*(payment|cash|coin|transaction)|"
    r"electronic coin|digital coin|anonymous.*transaction|fair payment|"
    r"payment system|electronic currency|digital currency|b-?money|bit gold|hashcash|"
    r"proof.?of.?work|client puzzle|pricing function|cpu.?cost|minting|coin|scrip)\b",
    re.I,
)
KW_TIMESTAMP_MERKLE = re.compile(
    r"\b(time-?stamp|timestamping|merkle|hash chain|hash tree|hash-?based|"
    r"authenticated data|byzantine|quorum system|quorum replication|consensus|"
    r"state machine replication|gossip|epidemic|broadcast protocol|"
    r"peer-?to-?peer|p2p|dht|distributed hash|sybil|delaying function|"
    r"verifiable delay|time-?lock|timed.?release)\b",
    re.I,
)
KW_CRYPTO_ECC = re.compile(
    r"\b(elliptic curve|ecdsa|secp|koblitz|sha-?256|sha-?1|hash function|"
    r"merkle.?damg|collision|digital signature|zero-?knowledge|public key|"
    r"cryptograph|cipher|secret sharing|threshold|oblivious|commitment|anonymous)\b",
    re.I,
)
KW_WIN_SYS = re.compile(
    r"\b(windows|win32|c\+\+|socket|network|implementation|prototype|system|"
    r"wallet|distributed|scalable|protocol|software|client|server)\b",
    re.I,
)

people = {}

def ensure_person(key, name):
    if key not in people:
        people[key] = {
            "canonical_key": key,
            "display_name": name,
            "sources": set(),
            "old_tiers": set(),
            "in_existing_repo": False,
            "age_class": "UNKNOWN",
            "verified_birth_year": None,
            "region_class": "UNKNOWN",
            "exposure_class": "UNKNOWN",
            "work_count": 0,
            "total_citations": 0,
            "first_year": None,
            "last_year": None,
            "domains": set(),
            "channels": set(),
            "institutions": set(),
            "degrees": set(),
            "titles": [],
            "hard_excluded": False,
            "hard_exclude_reason": [],
            "is_control_prolific": False,
        }
    return people[key]

def upd_years(p, fy, ly):
    if fy and 1950 <= fy <= 2026:
        p["first_year"] = fy if p["first_year"] is None else min(p["first_year"], fy)
    if ly and 1950 <= ly <= 2026:
        p["last_year"] = ly if p["last_year"] is None else max(p["last_year"], ly)

# 1. Stage 2
with open(f"{BASE}/stage2_filtered.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        k = norm_key(r["canonical_key"] or r["display_name"])
        if not k or len(k) < 4: continue
        p = ensure_person(k, r["display_name"])
        p["sources"].add("stage1_2")
        p["old_tiers"].add(r["stage2_tier"])
        if r["in_existing_repo"].lower() in ("true", "1", "yes"): p["in_existing_repo"] = True
        p["age_class"] = r["age_class"]
        vby = safe_int(r["verified_birth_year"])
        if vby: p["verified_birth_year"] = vby
        p["region_class"] = r["region_class"]
        p["exposure_class"] = r["exposure_class"]
        p["work_count"] = max(p["work_count"], safe_int(r["work_count"], 0))
        upd_years(p, safe_int(r["first_year"]), safe_int(r["last_year"]))
        for d in ("crypto", "monetary", "probability", "systems_p2p"):
            if str(r.get(d, "")).lower() in ("true", "1", "yes"): p["domains"].add(d)
        for ch in (r.get("macro_channels") or "").split(";"):
            if ch.strip(): p["channels"].add(ch.strip())
        for inst in (r.get("institutions") or "").split(";"):
            if inst.strip(): p["institutions"].add(inst.strip())
        for deg in (r.get("degrees") or "").split(";"):
            if deg.strip(): p["degrees"].add(deg.strip())
        if r.get("sample_title"): p["titles"].append(r["sample_title"].strip())
        if r["stage2_tier"] in ("EXCLUDED_REGION", "EXCLUDED_AGE_OR_SENIOR") or r["region_class"] == "EXCLUDED_REGION_EAST_AU" or r["age_class"] == "EXCLUDED_AGE":
            p["hard_excluded"] = True
            p["hard_exclude_reason"].append(r["stage2_tier"])
        if r["stage2_tier"] == "CONTROL_ACADEMIC_OR_PUBLIC" or r["exposure_class"] in ("CONTROL_KNOWN_FIGURE", "PROLIFIC_ACADEMIC"):
            p["is_control_prolific"] = True

# 2. Phase 2
with open(f"{BASE}/phase2_expansion_pool.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        k = norm_key(r["canonical_key"] or r["display_name"])
        if not k or len(k) < 4: continue
        p = ensure_person(k, r["display_name"])
        p["sources"].add("phase2")
        p["old_tiers"].add(r["phase2_tier"])
        if r["in_existing_repo"].lower() in ("true", "1", "yes"): p["in_existing_repo"] = True
        p["work_count"] = max(p["work_count"], safe_int(r["p2_work_count"], 0) + safe_int(r["s1_work_count"], 0))
        upd_years(p, safe_int(r["first_p2_year"]), safe_int(r["last_p2_year"]))
        vby = safe_int(r["verified_birth_year"])
        if vby: p["verified_birth_year"] = vby
        for ch in (r.get("p2_channels") or "").split(";"):
            if ch.strip(): p["channels"].add(ch.strip())
        for inst in (r.get("institutions") or "").split(";"):
            if inst.strip(): p["institutions"].add(inst.strip())
        for deg in (r.get("degrees") or "").split(";"):
            if deg.strip(): p["degrees"].add(deg.strip())
        if r.get("sample_title"): p["titles"].append(r["sample_title"].strip())
        if r["phase2_tier"] == "P2_EXCLUDED_AGE":
            p["hard_excluded"] = True
            p["hard_exclude_reason"].append("P2_EXCLUDED_AGE")
        if r["phase2_tier"] == "P2_CONTROL_KNOWN_OR_PROLIFIC":
            p["is_control_prolific"] = True

# 3. Phase 3 & 4
for phase_name, fn, tcol in [
    ("phase3", "phase3_expansion_pool.csv", "phase3_tier"),
    ("phase4", "phase4_expansion_pool.csv", "phase4_tier"),
]:
    with open(f"{BASE}/{fn}", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = norm_key(r["canonical_key"] or r["display_name"])
            if not k or len(k) < 4: continue
            p = ensure_person(k, r["display_name"])
            p["sources"].add(phase_name)
            p["old_tiers"].add(r[tcol])
            p["work_count"] = max(p["work_count"], safe_int(r["work_count"], 0))
            p["total_citations"] = max(p["total_citations"], safe_int(r["total_citations"], 0))
            upd_years(p, safe_int(r["first_year"]), safe_int(r["last_year"]))
            for d in (r.get("domains") or "").split(";"):
                if d.strip(): p["domains"].add(d.strip())
            for inst in (r.get("direct_institutions") or "").split(";"):
                if inst.strip():
                    p["institutions"].add(inst.strip())
                    if p["region_class"] == "UNKNOWN": p["region_class"] = "VERIFIED_WEST"
            if r.get("sample_title"): p["titles"].append(r["sample_title"].strip())
            if "CONTROL" in r[tcol]: p["is_control_prolific"] = True

# Enrich titles from stage1_pool.json
if os.path.exists(f"{BASE}/stage1_pool.json"):
    s1j = json.load(open(f"{BASE}/stage1_pool.json"))
    entries = s1j if isinstance(s1j, list) else s1j.get("people", s1j.get("persons", []))
    if isinstance(entries, dict): entries = list(entries.values())
    for e in entries:
        if not isinstance(e, dict): continue
        k = norm_key(e.get("canonical_key") or e.get("display_name") or "")
        if k in people:
            for w in (e.get("works") or [])[:10]:
                if isinstance(w, dict) and w.get("title"):
                    t = str(w["title"]).strip()
                    if t and t not in people[k]["titles"]:
                        people[k]["titles"].append(t)

def is_full_name(name):
    parts = [x for x in re.split(r"[\s\-]+", name.strip()) if x]
    if len(parts) < 2: return False
    first = parts[0].replace(".", "")
    return len(first) > 1

stats = Counter()
rows = []

for k, p in people.items():
    stats["total_merged_unique"] += 1
    all_titles = " | ".join(p["titles"])

    # Drop obvious biology false positives from OpenAlex keyword collisions
    if all_titles and KW_BIO_NOISE.search(all_titles) and not KW_ECASH.search(all_titles) and not KW_CRYPTO_ECC.search(all_titles):
        stats["bio_noise_filtered"] += 1
        continue

    vby = p["verified_birth_year"]
    if vby and (vby < 1961 or vby > 1982):
        p["hard_excluded"] = True
        p["hard_exclude_reason"].append(f"birth_{vby}")
    if p["first_year"] and p["first_year"] < 1985:
        p["hard_excluded"] = True
        p["hard_exclude_reason"].append(f"too_early_{p['first_year']}")

    is_audited = (k in ALREADY_AUDITED_OR_FAMOUS_FACULTY) or p["in_existing_repo"]
    if p["work_count"] >= 15 and (p["last_year"] or 0) >= 2012:
        p["is_control_prolific"] = True

    if p["hard_excluded"]:
        stats["hard_excluded_verified_conflict"] += 1
        bucket = "HARD_EXCLUDED"
    elif is_audited:
        stats["already_audited_or_known_faculty"] += 1
        bucket = "ALREADY_AUDITED"
    elif p["is_control_prolific"]:
        stats["verified_prolific_academic_or_famous"] += 1
        bucket = "PROLIFIC_CONTROL"
    else:
        stats["surviving_unverified_rescue_pool"] += 1
        bucket = "RESCUED_POOL"

    old_buried_reasons = []
    if p["region_class"] in ("UNKNOWN", "UNKNOWN_REGION"): old_buried_reasons.append("UNKNOWN_REGION")
    if len(p["domains"]) <= 1: old_buried_reasons.append(f"DOMAINS_{len(p['domains'])}")
    if len(p["channels"]) <= 1: old_buried_reasons.append("SINGLE_CHANNEL")
    if p["work_count"] <= 2 and (p["last_year"] or 9999) <= 2007: old_buried_reasons.append("SPARSE_VANISHING_1_2_WORKS")
    if any("RESERVE" in t or "SINGLE_DOMAIN" in t or "EXTERNAL_COAUTHOR" in t for t in p["old_tiers"]):
        old_buried_reasons.append("OLD_TIER3_RESERVE")

    # Zero-Penalty Rescue Score (missing fields = 0, NEVER negative!)
    score = 0
    hits = []
    ly, fy = p["last_year"], p["first_year"]
    if ly and 1993 <= ly <= 2007:
        score += 22
        hits.append(f"vanished_pre2008({ly})")
        if 1995 <= ly <= 2006:
            score += 6
            hits.append("peak_vanish_95_06")
    elif ly and ly == 2008:
        score += 12
        hits.append("last_2008")
    elif ly and 1988 <= ly <= 1992:
        score += 8
        hits.append(f"early_vanish({ly})")

    ecash_hits = len(set(m.group(0).lower() for m in KW_ECASH.finditer(all_titles)))
    ts_hits = len(set(m.group(0).lower() for m in KW_TIMESTAMP_MERKLE.finditer(all_titles)))
    crypto_hits = len(set(m.group(0).lower() for m in KW_CRYPTO_ECC.finditer(all_titles)))
    sys_hits = len(set(m.group(0).lower() for m in KW_WIN_SYS.finditer(all_titles)))

    if ecash_hits > 0:
        score += min(32, 20 + 6 * (ecash_hits - 1))
        hits.append(f"ecash_pow({ecash_hits})")
    if ts_hits > 0:
        score += min(24, 14 + 5 * (ts_hits - 1))
        hits.append(f"ts_p2p_bft({ts_hits})")
    if crypto_hits > 0:
        score += min(16, 10 + 3 * (crypto_hits - 1))
        hits.append(f"crypto_ecc({crypto_hits})")
    if sys_hits > 0:
        score += min(10, 6 + 2 * (sys_hits - 1))
        hits.append(f"sys_impl({sys_hits})")

    deg_str = " ".join(p["degrees"]).lower()
    is_non_phd = any(x in deg_str for x in ("m.eng", "s.b.", "m.s.", "master", "b.s.", "eng"))
    is_putnam = any("putnam" in c.lower() for c in p["channels"]) or p["age_class"] == "PUTNAM_IN_WINDOW"
    is_patent = any("patent" in c.lower() for c in p["channels"])

    if p["region_class"] == "VERIFIED_WEST":
        score += 8
        hits.append("verified_west")
    if is_non_phd:
        score += 12
        hits.append("non_phd_eng")
    elif "ph" in deg_str:
        score += 5
        hits.append("phd")
    if is_putnam:
        score += 10
        hits.append("putnam")
    if is_patent:
        score += 10
        hits.append("patent")
    if len(p["domains"]) >= 2:
        score += 8 * min(3, len(p["domains"]) - 1)
        hits.append(f"multi_dom({len(p['domains'])})")
    if p["total_citations"] >= 20:
        score += 8
        hits.append(f"cit({p['total_citations']})")
    elif p["total_citations"] >= 5:
        score += 4
        hits.append(f"cit({p['total_citations']})")

    full_name_ok = is_full_name(p["display_name"])
    if full_name_ok: score += 4

    # Assign primary rescue track
    if is_non_phd:
        track = "R2_NON_PHD_ENG_VANISHER"
    elif ecash_hits > 0:
        track = "R1_ECASH_POW_VANISHER"
    elif ts_hits > 0:
        track = "R3_TIMESTAMP_P2P_BFT_VANISHER"
    elif is_putnam or is_patent or crypto_hits > 0:
        track = "R4_CRYPTO_PATENT_PUTNAM_SILENT"
    else:
        track = "R5_OTHER_SILENT"

    if bucket == "RESCUED_POOL":
        stats[f"track_{track}"] += 1
        if "OLD_TIER3_RESERVE" in old_buried_reasons: stats["rescued_from_old_tier3_reserve"] += 1
        if "UNKNOWN_REGION" in old_buried_reasons: stats["rescued_unknown_region"] += 1
        if "SPARSE_VANISHING_1_2_WORKS" in old_buried_reasons: stats["rescued_sparse_1_2_works"] += 1

    rows.append({
        "bucket": bucket,
        "track": track,
        "rescue_score": score,
        "full_name_ok": full_name_ok,
        "display_name": p["display_name"],
        "canonical_key": k,
        "was_old_reserve": "OLD_TIER3_RESERVE" in old_buried_reasons,
        "old_tiers": ";".join(sorted(p["old_tiers"])),
        "old_buried_reasons": ";".join(old_buried_reasons),
        "sources": ";".join(sorted(p["sources"])),
        "channels": ";".join(sorted(p["channels"])),
        "domains": ";".join(sorted(p["domains"])),
        "domain_count": len(p["domains"]),
        "work_count": p["work_count"],
        "total_citations": p["total_citations"],
        "first_year": fy or "",
        "last_year": ly or "",
        "verified_birth_year": vby or "",
        "region_class": p["region_class"],
        "institutions": ";".join(sorted(p["institutions"]))[:120],
        "degrees": ";".join(sorted(p["degrees"]))[:80],
        "hits": ";".join(hits),
        "sample_titles": all_titles[:240],
    })

pool = [r for r in rows if r["bucket"] == "RESCUED_POOL" and r["full_name_ok"]]
pool.sort(key=lambda x: (-x["rescue_score"], -x["total_citations"], x["canonical_key"]))

cols = list(rows[0].keys())
with open(f"{BASE}/rescreen_no_missing_penalty_full.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in sorted(rows, key=lambda x: (x["bucket"] != "RESCUED_POOL", -x["rescue_score"])):
        w.writerow(r)

with open(f"{BASE}/rescreen_no_missing_penalty_top60.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in pool[:60]:
        w.writerow(r)

summary = dict(stats)
with open(f"{BASE}/rescreen_no_missing_penalty_summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("=== CLEAN ZERO-PENALTY RE-SCREEN SUMMARY ===")
for kk, vv in sorted(summary.items()):
    print(f"  {kk}: {vv}")

for tr in ["R1_ECASH_POW_VANISHER", "R2_NON_PHD_ENG_VANISHER", "R3_TIMESTAMP_P2P_BFT_VANISHER", "R4_CRYPTO_PATENT_PUTNAM_SILENT"]:
    sub = [r for r in pool if r["track"] == tr][:12]
    print(f"\n=== {tr} (Top {len(sub)}) ===")
    for i, r in enumerate(sub, 1):
        tag = "[OLD-RES]" if r["was_old_reserve"] else "[UNAUD]"
        print(f"  {i:2d}. ({r['rescue_score']:2d}) {tag} {r['display_name']} | {r['first_year']}-{r['last_year']} w={r['work_count']} cit={r['total_citations']} dom={r['domain_count']} reg={r['region_class']} | {r['institutions'][:35]}")
        print(f"      title={r['sample_titles'][:125]}")
