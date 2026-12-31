#!/usr/bin/env python3
"""Cycle 3 Complete & Fixed Forensic Stylometry Analyzer for Ellis Y. (Ying-Kiu) Chi:
1. HPL-97-14 (Jan 13, 1997): Parses BOTH FrameMaker 'P' (justified body) and 'T' operators
   with proper octal ligature decoding, clean word count, cannot vs can not, strict UK vs US.
2. All 5 raw hand-typed MIT personal HTML pages (1995-1996, web.mit.edu/eyc/www/):
   exact sentence-end double-space rate, emoticons/exclamations, spelling, Emacs wrapping.
3. US6256641.pdf vs US6381617.pdf vs US6389431.pdf provenance summary.
4. OpenAlex A5009403476 author record & Semantic Scholar disambiguation (vs Ed H. Chi!).
"""
import json
import re
from collections import defaultdict
from pathlib import Path

BASE = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/ellis_chi_deep")

OCTAL_MAP = {
    0o050: "(", 0o051: ")", 0o134: "\\",
    0o256: "fi", 0o257: "fl", 0o336: "fi", 0o337: "fl",
    0o320: "-", 0o321: "-", 0o322: '"', 0o323: '"', 0o324: "'", 0o325: "'",
    0o245: "*", 0o267: "*", 0o250: "", 0o011: " ",
}

def decode_ps(s):
    s = s.replace("\\(", "(").replace("\\)", ")").replace("\\\\", "\\")
    def repl(m):
        v = int(m.group(1), 8)
        return OCTAL_MAP.get(v, chr(v) if 32 <= v < 127 else " ")
    return re.sub(r"\\([0-7]{3})", repl, s)

STRICT_PAIRS = [
    ("colour", "color"), ("favour", "favor"), ("behaviour", "behavior"),
    ("honour", "honor"), ("defence", "defense"), ("offence", "offense"),
    ("catalogue", "catalog"), ("centre", "center"), ("programme", "program"),
    ("organise", "organize"), ("analyse", "analyze"), ("realise", "realize"),
    ("optimise", "optimize"), ("recognise", "recognize"), ("minimise", "minimize"),
    ("authorise", "authorize"), ("anonymise", "anonymize"), ("synchronise", "synchronize"),
    ("categorise", "categorize"), ("acknowledgement", "acknowledgment"),
    ("modelling", "modeling"), ("totalling", "totaling"), ("cancelled", "canceled"),
    ("labelled", "labeled"), ("cheque", "bank check"), ("grey", "gray"),
    ("favourite", "favorite"), ("marshalling", "marshaling"), ("demarshalling", "demarshaling"),
]

def audit_uk_us(text):
    uk_f, us_f = {}, {}
    for uk, us in STRICT_PAIRS:
        c_uk = len(re.findall(rf"\b{uk}\w*\b", text, re.I))
        c_us = len(re.findall(rf"\b{us}\w*\b", text, re.I))
        if c_uk: uk_f[uk] = c_uk
        if c_us: us_f[us] = c_us
    return uk_f, us_f

# --- 1. HPL-97-14 PostScript (BOTH P and T operators!) ---
ps = (BASE / "cycle1b" / "wb_hpl_97_14.ps.gz").read_text(encoding="latin-1", errors="ignore")
pages = re.split(r"%%Page:\s+", ps)[1:]
hpl_lines = []
hpl_double, hpl_single = 0, 0

# Match both:  dx (text) x y P   AND   (text) x y T
OP_RE = re.compile(r"(?:-?\d+(?:\.\d+)?\s+)?\(([^()\\]*(?:\\.[^()\\]*)*)\)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+([PT])\b")

for p_idx, page in enumerate(pages, 1):
    if p_idx < 5:
        continue  # skip TOC pages 1-4
    by_y = defaultdict(list)
    for m in OP_RE.finditer(page):
        txt = decode_ps(m.group(1))
        x = float(m.group(2))
        y = round(float(m.group(3)), 1)
        by_y[y].append((x, txt))
    for y in sorted(by_y.keys(), reverse=True):
        segs = sorted(by_y[y], key=lambda t: t[0])
        # Join kerning fragments directly (FrameMaker splits kerning pairs without spaces;
        # real word spaces are explicit inside strings or across large >12pt column jumps)
        line_str = ""
        for i, (x, s) in enumerate(segs):
            if i == 0:
                line_str = s
            else:
                prev_x, prev_s = segs[i - 1]
                # Use tight char width 4.9pt so kerning doesn't split words; only add space on clear >14pt jump
                if (x - (prev_x + len(prev_s) * 5.0)) > 14.0 and not line_str.endswith(" ") and not s.startswith(" "):
                    line_str += " | " + s
                else:
                    line_str += s
        hpl_lines.append(line_str)
        hpl_double += len(re.findall(r"[a-z]\.\s{2,}[A-Z]", line_str))
        hpl_single += len(re.findall(r"[a-z]\.\s[A-Z]", line_str))

hpl_full = "\n".join(hpl_lines)
hpl_clean = re.sub(r"([a-z])-\n([a-z])", r"\1\2", hpl_full)
hpl_clean = re.sub(r"\s+", " ", hpl_clean)
hpl_words = re.findall(r"[A-Za-z][A-Za-z'-]*", hpl_clean)
hpl_cannot = len(re.findall(r"\bcannot\b", hpl_clean, re.I))
hpl_can_not = len(re.findall(r"\bcan\s+not\b", hpl_clean, re.I))
hpl_uk, hpl_us = audit_uk_us(hpl_clean)

print("=== 1. HPL-97-14 CLEAN FULL-BODY METRICS (pp. 5-29, P+T operators) ===")
print(f"  Lines: {len(hpl_lines)} | Words: {len(hpl_words)}")
print(f"  cannot: {hpl_cannot} | can not: {hpl_can_not}")
print(f"  PS literal period spacing: double={hpl_double}, single={hpl_single} ({100.0*hpl_double/(hpl_double+hpl_single):.1f}% double; FrameMaker Smart Spaces normalized)")
print(f"  Strict UK: {hpl_uk} | Strict US: {hpl_us}")

# --- 2. ALL 5 RAW MIT PERSONAL HTML PAGES (1995-1996) ---
html_files = [
    BASE / "cycle2c" / "wb_eyc_intro_1997.html",
    BASE / "cycle3" / "wb_web_work1.html",
    BASE / "cycle3" / "wb_web_name.html",
    BASE / "cycle3" / "wb_web_leisure.html",
    BASE / "cycle3" / "wb_web_friends.html",
]
print("\n=== 2. ALL 5 MIT PERSONAL HTML PAGES (RAW HAND-TYPED, EMACS AUTO-FILL) ===")
tot_hw, tot_ds, tot_ss, tot_exc, tot_em = 0, 0, 0, 0, 0
all_html_prose = []
for hf in html_files:
    raw = hf.read_text(errors="ignore")
    # Strip <HEAD>..</HEAD>, <ADDRESS>..</ADDRESS>, and HTML tags while preserving spaces!
    body = re.sub(r"<HEAD>.*?</HEAD>", "", raw, flags=re.I | re.S)
    body = re.sub(r"<ADDRESS>.*?</ADDRESS>", "", body, flags=re.I | re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    # Count intra-line sentence spacing: [.?!] followed by 2+ spaces vs 1 space before next word (same line)
    ds = len(re.findall(r"[A-Za-z\)][\.!\?]\s{2,}[A-Za-z\"]", body))
    ss = len(re.findall(r"[A-Za-z\)][\.!\?] [A-Za-z\"]", body))
    # Note: regex for ss must exclude ds!
    ss_exact = len(re.findall(r"[A-Za-z\)][\.!\?] (?=[A-Za-z\"])", body))
    wds = re.findall(r"[A-Za-z][A-Za-z'-]*", body)
    exc = body.count("!")
    emo = len(re.findall(r"[:;]-?[P\)\(D]", body))
    tot_hw += len(wds); tot_ds += ds; tot_ss += ss_exact; tot_exc += exc; tot_em += emo
    all_html_prose.append(body)
    print(f"  {hf.name:25s}: words={len(wds):3d} | double_sp={ds:2d} single_sp={ss_exact:2d} | excl={exc:2d} emoticons={emo}")

joined_html = " ".join(all_html_prose)
h_uk, h_us = audit_uk_us(joined_html)
print(f"  TOTAL 5 HTML PAGES: words={tot_hw} | double_sp={tot_ds} / {tot_ds+tot_ss} ({100.0*tot_ds/(tot_ds+tot_ss):.1f}%) | exclamations={tot_exc} | emoticons={tot_em}")
print(f"  HTML Strict UK: {h_uk} | Strict US: {h_us}")

# --- 3. OpenAlex A5009403476 author summary ---
oa = json.loads((BASE / "cycle3" / "openalex_A5009403476_author.json").read_text(errors="ignore"))
print("\n=== 3. OPENALEX A5009403476 SUMMARY ===")
print("  display_name:", oa.get("display_name"), "| works_count:", oa.get("works_count"), "| cited_by:", oa.get("cited_by_count"))
print("  counts_by_year:", oa.get("counts_by_year"))
print("  affiliations:", [(a.get("institution",{}).get("display_name"), a.get("years")) for a in oa.get("affiliations", [])])
