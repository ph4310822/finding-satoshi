#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stylometry / term scanner for cypherpunks 1992-1998 archives + hashcash mailing list.

Inputs (all raw, saved locally):
  raw/cypherpunks/cyp-YYYY.txt   (cryptome.org yearly archives, via GitHub Famicoman mirror)
  raw/hashcash/hashcash-gmane-nntp.mbox  (Gmane NNTP gmane.mail.spam.hashcash)

Outputs:
  derived/author_stats.csv       one row per author (email-keyed)
  derived/author_stats.json      same, nested, with keyword detail
  derived/message_index.csv      per-message index (author, date, words, message-id, keywords)
  derived/summary.json           corpus-level aggregates

Metrics (own text only: quoted lines and signatures removed):
  double_space_rate   fraction of sentence boundaries written with 2+ spaces
  emdash_per_10k      U+2014 count per 10k words
  email_hyphen / email_plain   "e-mail" vs "email"
  avg_sentence_len    mean words per sentence
  I / we_our_us       first-person singular vs plural pronoun counts
  abbrev_per_1000     contractions (it's, don't, ...) per 1000 words
  keywords            hashcash, b-money, bit gold, e-cash, timestamp, P2P, bitcoin, ...
"""
import os
import re
import sys
import json
import csv
import glob
import gzip
from collections import defaultdict, Counter

BASE = os.path.dirname(os.path.abspath(__file__))
RAW_CYP = os.path.join(BASE, "raw", "cypherpunks")
RAW_HC = os.path.join(BASE, "raw", "hashcash")
DERIVED = os.path.join(BASE, "derived")
os.makedirs(DERIVED, exist_ok=True)

# ---------------------------------------------------------------- mbox splitting

FROM_SEP = re.compile(r"^From \S+.*\d{4}\s*$")
HEADER_END = re.compile(r"^\s*$")


def iter_mbox(path):
    """Yield (header_text, body_text) for each message in an mbox-ish file (.txt or .txt.gz)."""
    header_lines = []
    body_lines = []
    in_body = False
    started = False
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n").rstrip("\r")
            if FROM_SEP.match(line):
                if started:
                    yield ("\n".join(header_lines), "\n".join(body_lines))
                header_lines, body_lines, in_body, started = [], [], False, True
                continue
            if not started:
                continue
            if not in_body:
                if HEADER_END.match(line):
                    in_body = True
                    continue
                header_lines.append(line)
            else:
                body_lines.append(line)
    if started:
        yield ("\n".join(header_lines), "\n".join(body_lines))


def parse_headers(hdr):
    d = {}
    key = None
    for line in hdr.split("\n"):
        if line[:1] in (" ", "\t") and key:
            d[key] += " " + line.strip()
            continue
        m = re.match(r"^([A-Za-z0-9\-]+):\s*(.*)$", line)
        if m:
            key = m.group(1).lower()
            d[key] = m.group(2).strip()
    return d


ADDR_RE = re.compile(r"([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})")


def split_from(value):
    """Return (display_name, address) from a From header."""
    value = value or ""
    addr = ADDR_RE.search(value)
    addr = addr.group(1).lower() if addr else ""
    name = ADDR_RE.sub("", value)
    name = re.sub(r"[()<>\"]", "", name).strip()
    name = re.sub(r"\s+", " ", name).strip(" ,")
    if not addr:
        # fall back: whole string is the identifier
        addr = re.sub(r"\s+", " ", value).strip().lower()[:120]
    return name, addr

# ---------------------------------------------------------------- text cleaning

SIG_RE = re.compile(r"^(--|__|_{2,}|-=)\s*$")


def strip_quotes_and_sig(body):
    """Remove quoted lines (>, |, indented citation) and everything after a signature marker.
    Returns own_text."""
    out = []
    for line in body.split("\n"):
        if SIG_RE.match(line.strip()):
            break
        if line.lstrip().startswith(">"):
            continue
        # MHonArc / mailman style attrib "<name> writes:" is kept (it's own text)
        out.append(line)
    return "\n".join(out)


def norm_text(t):
    """Collapse line-wrapping so sentence boundaries survive, but keep double spaces."""
    # join lines that don't end a paragraph
    t = t.replace("\r", "")
    # remove trailing spaces before newline (they are wrap artifacts, not typing)
    t = re.sub(r"[ \t]+\n", "\n", t)
    # merge wrapped lines: newline -> space
    t = re.sub(r"\n", " ", t)
    t = re.sub(r"[ \t]{3,}", "  ", t)
    return t.strip()

# ---------------------------------------------------------------- metrics

WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\-]*")

# abbreviations / initials that are NOT sentence ends
ABBREV = {
    "e.g", "i.e", "etc", "vs", "Mr", "Mrs", "Ms", "Dr", "Prof", "St", "Jr", "Sr",
    "Inc", "Ltd", "Co", "No", "pp", "cf", "approx", "Fig", "Nov", "Oct", "Sep",
    "Sept", "Dec", "Aug", "Jul", "Jun", "Jan", "Feb", "Mar", "Apr", "al",
}

# sentence boundary candidate: [.!?] then spaces then next non-space char
SENT_RE = re.compile(r"([.!?])([ ]{1,})(?=[^\s])")


def scan_text(text):
    """Compute raw counters for one message's own text."""
    c = Counter()
    n_words = 0
    words = WORD_RE.findall(text)
    n_words = len(words)
    c["words"] = n_words
    c["chars"] = len(text)

    # ---- sentence boundaries (double vs single space) ----
    ABBREV_LOWER = {a.lower() for a in ABBREV}
    accepted_ends = []
    for m in SENT_RE.finditer(text):
        punct = m.group(1)
        spaces = m.group(2)
        start = m.start()
        before = text[max(0, start - 12):start]
        # skip ellipsis "... " and ".."
        if text[start - 1:start] == "." and punct == ".":
            continue
        # skip dotted abbreviations: e.g.  i.e.  etc.
        tail = re.search(r"([A-Za-z][A-Za-z.]*)$", before)
        if tail:
            tok = tail.group(1).rstrip(".").lower()
            if tok in ABBREV_LOWER:
                continue
            if len(tok) == 1 and tok.isalpha():  # single initial "J. Smith"
                continue
        # skip decimal numbers "3.5"
        if punct == "." and start > 0 and text[start - 1].isdigit():
            nxt = text[m.end():m.end() + 1]
            if nxt.isdigit():
                continue
        c["sent_boundaries"] += 1
        if len(spaces) >= 2:
            c["sent_double"] += 1
        else:
            c["sent_single"] += 1
        c["sentences"] += 1
        accepted_ends.append(m.end())

    # ---- punctuation ----
    c["em_dash"] = text.count("\u2014")
    c["en_dash"] = text.count("\u2013")
    c["double_hyphen_sp"] = len(re.findall(r" -- ", text))          # " -- "
    c["single_hyphen_sp"] = len(re.findall(r"(?<!-)- (?!-)", text))  # " - "
    c["ellipsis_dots"] = len(re.findall(r"\.\.\.", text))
    c["ellipsis_char"] = text.count("\u2026")
    c["straight_quote"] = text.count('"')
    c["curly_quote"] = text.count("\u201c") + text.count("\u201d")

    # ---- e-mail vs email ----
    c["email_hyphen"] = len(re.findall(r"\be-mail", text, re.I))
    c["email_plain"] = len(re.findall(r"\bemail", text, re.I))

    # ---- pronouns ----
    c["I"] = len(re.findall(r"(?<![A-Za-z'/-])I(?![A-Za-z'/])", text))
    c["we"] = len(re.findall(r"\b(?:we|We|us|Us|our|Our|ours|Ours|ourselves)\b", text))

    # ---- contractions ----
    c["contractions"] = len(re.findall(
        r"\b(?:it's|that's|don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|won't|"
        r"wouldn't|couldn't|shouldn't|I'm|I've|I'd|I'll|you're|you've|we're|we've|they're|"
        r"they've|there's|what's|who's|let's|he's|she's)\b", text, re.I))

    # ---- keywords (case-insensitive) ----
    c["kw_hashcash"] = len(re.findall(r"hash\s*cash", text, re.I))
    c["kw_bmoney"] = len(re.findall(r"\bb[\s\-_]?money\b", text, re.I))
    c["kw_bitgold"] = len(re.findall(r"\bbit\s*gold\b", text, re.I))
    c["kw_ecash"] = len(re.findall(r"\be[\s\-_]?cash\b", text, re.I))
    c["kw_timestamp"] = len(re.findall(r"\btime[\s\-_]?stamp", text, re.I))
    c["kw_p2p"] = len(re.findall(r"\bp2p\b|\bpeer[\s\-]to[\s\-]peer\b", text, re.I))
    c["kw_bitcoin"] = len(re.findall(r"\bbitcoins?\b", text, re.I))
    c["kw_bit_coin_spaced"] = len(re.findall(r"\bbit\s+coin\b", text, re.I))
    c["kw_digicash"] = len(re.findall(r"\bdigi\s*cash\b", text, re.I))
    c["kw_chaum"] = len(re.findall(r"\bchaum\b", text, re.I))
    c["kw_weidai"] = len(re.findall(r"\bwei\s+dai\b", text, re.I))
    c["kw_adam_back"] = len(re.findall(r"\badam\s+back\b", text, re.I))
    c["kw_crypto_anon"] = len(re.findall(r"\banon(?:ymous)?\s+remailer|\bmix\s*master\b", text, re.I))
    c["kw_money"] = len(re.findall(r"\b(?:money|currency|coin|coins|cash)\b", text, re.I))
    c["kw_trust"] = len(re.findall(r"\btrust(?:ed|less)?\b", text, re.I))
    c["kw_double_spend"] = len(re.findall(r"double[\s\-]?spend", text, re.I))

    # ---- sentence-length histogram ----
    sent_lens = []
    start = 0
    for p in accepted_ends + [len(text)]:
        seg = text[start:p]
        w = len(WORD_RE.findall(seg))
        if w > 0:
            sent_lens.append(w)
        start = p
    c["sent_len_hist"] = sent_lens

    # ---- crude spelling signals ----
    c["brit_our"] = len(re.findall(r"\b\w*(?:colour|favour|neighbour|behaviour|honour|labour|humour|flavour|rumour|valour)\b", text, re.I))
    c["brit_ise"] = len(re.findall(r"\b\w+(?:ise|ised|ising|isation)\b", text, re.I))
    c["amer_ize"] = len(re.findall(r"\b\w+(?:ize|ized|izing|ization)\b", text, re.I))
    return c


class AuthorAcc:
    __slots__ = ("counters", "msgs", "dates", "emails_seen", "subjects_sample", "message_ids")

    def __init__(self):
        self.counters = Counter()
        self.msgs = 0
        self.dates = []
        self.emails_seen = Counter()
        self.subjects_sample = []
        self.message_ids = []

    def add(self, counters, date, message_id):
        self.msgs += 1
        for k, v in counters.items():
            if k == "sent_len_hist":
                if not isinstance(self.counters.get("sent_len_hist"), Counter):
                    self.counters["sent_len_hist"] = Counter()
                self.counters["sent_len_hist"].update(v)
            else:
                self.counters[k] += v
        if date:
            self.dates.append(date)
        if message_id:
            self.message_ids.append(message_id)


def decode_body(h, body):
    """Decode quoted-printable / base64 bodies so whitespace measurements see real text."""
    cte = (h.get("content-transfer-encoding", "") or "").lower().strip()
    if not cte:
        return body
    try:
        raw = body.encode("latin-1", "replace")
        if "quoted-printable" in cte:
            import quopri
            return quopri.decodestring(raw).decode("utf-8", "replace")
        if "base64" in cte:
            import base64
            cleaned = re.sub(rb"[^A-Za-z0-9+/=]", b"", raw)
            return base64.b64decode(cleaned, validate=False).decode("utf-8", "replace")
    except Exception:
        return body
    return body


def process_corpus(name, files, authors_by_corpus, msg_index):
    """authors_by_corpus: dict corpus_name -> dict addr -> AuthorAcc"""
    n_msgs = 0
    store = authors_by_corpus.setdefault(name, {})
    for path in files:
        per_file = 0
        for hdr, body in iter_mbox(path):
            h = parse_headers(hdr)
            fromh = h.get("from", "")
            name_disp, addr = split_from(fromh)
            if not addr:
                continue
            body = decode_body(h, body)
            own = strip_quotes_and_sig(body)
            text = norm_text(own)
            c = scan_text(text)
            acc = store.setdefault(addr, AuthorAcc())
            acc.emails_seen[name_disp] += 1
            if len(acc.subjects_sample) < 3:
                acc.subjects_sample.append(h.get("subject", "")[:90])
            acc.add(c, h.get("date", ""), h.get("message-id", ""))
            n_msgs += 1
            per_file += 1
            msg_index.append({
                "corpus": name,
                "file": os.path.basename(path),
                "from_addr": addr,
                "from_name": name_disp,
                "date": h.get("date", ""),
                "subject": h.get("subject", "")[:120],
                "message_id": h.get("message-id", ""),
                "words": c["words"],
                "sent_boundaries": c["sent_boundaries"],
                "sent_double": c["sent_double"],
                "em_dash": c["em_dash"],
                "email_hyphen": c["email_hyphen"],
                "email_plain": c["email_plain"],
                "I": c["I"],
                "we": c["we"],
                "kw_hashcash": c["kw_hashcash"],
                "kw_bmoney": c["kw_bmoney"],
                "kw_bitgold": c["kw_bitgold"],
                "kw_ecash": c["kw_ecash"],
                "kw_timestamp": c["kw_timestamp"],
                "kw_p2p": c["kw_p2p"],
                "kw_bitcoin": c["kw_bitcoin"],
            })
        print(f"  {os.path.basename(path):24s} {per_file:7d} msgs", flush=True)
    return n_msgs


def rate(num, den):
    return (num / den) if den else None


def main():
    authors_by_corpus = {}
    msg_index = []

    print("== cypherpunks 1992-1998 ==", flush=True)
    cyp_files = sorted(glob.glob(os.path.join(RAW_CYP, "cyp-*.txt")))
    total_cyp = process_corpus("cypherpunks", cyp_files, authors_by_corpus, msg_index)
    print("total cypherpunks msgs:", total_cyp, flush=True)

    print("== hashcash (gmane NNTP) ==", flush=True)
    hc_files = sorted(glob.glob(os.path.join(RAW_HC, "*.mbox")))
    total_hc = process_corpus("hashcash", hc_files, authors_by_corpus, msg_index)
    print("total hashcash msgs:", total_hc, flush=True)

    # merge across corpora -> per addr combined AuthorAcc
    authors = {}
    for corp, store in authors_by_corpus.items():
        for addr, acc in store.items():
            tgt = authors.setdefault(addr, AuthorAcc())
            tgt.msgs += acc.msgs
            tgt.emails_seen.update(acc.emails_seen)
            tgt.dates.extend(acc.dates)
            tgt.message_ids.extend(acc.message_ids)
            for k, v in acc.counters.items():
                if k == "sent_len_hist":
                    if not isinstance(tgt.counters.get("sent_len_hist"), Counter):
                        tgt.counters["sent_len_hist"] = Counter()
                    tgt.counters["sent_len_hist"].update(v)
                else:
                    tgt.counters[k] += v

    # ------------------------------------------------------------ per-author rows
    rows = []
    for addr, acc in authors.items():
        C = acc.counters
        hist = C.get("sent_len_hist")
        # median sentence length from histogram
        median = None
        if hist:
            total = sum(hist.values())
            if total:
                cum = 0
                ordered = sorted(hist.items())
                half = total / 2.0
                for length, cnt in ordered:
                    cum += cnt
                    if cum >= half:
                        median = length
                        break
        words = C["words"]
        b = C["sent_boundaries"]
        dh = C["email_hyphen"]
        dp = C["email_plain"]
        row = {
            "addr": addr,
            "best_name": acc.emails_seen.most_common(1)[0][0] if acc.emails_seen else "",
            "name_variants": len(acc.emails_seen),
            "messages": acc.msgs,
            "words": words,
            "sentences": C["sentences"],
            "sent_boundaries": b,
            "sent_double": C["sent_double"],
            "double_space_rate": round(C["sent_double"] / b, 4) if b else None,
            "avg_sent_len": round(words / C["sentences"], 2) if C["sentences"] else None,
            "median_sent_len": median,
            "em_dash": C["em_dash"],
            "en_dash": C["en_dash"],
            "emdash_per_10k": round(C["em_dash"] * 10000.0 / words, 2) if words else None,
            "double_hyphen_sp": C["double_hyphen_sp"],
            "single_hyphen_sp": C["single_hyphen_sp"],
            "ellipsis_dots": C["ellipsis_dots"],
            "ellipsis_char": C["ellipsis_char"],
            "email_hyphen": dh,
            "email_plain": dp,
            "email_hyphen_share": round(dh / (dh + dp), 4) if (dh + dp) else None,
            "I": C["I"],
            "we_our_us": C["we"],
            "I_share": round(C["I"] / (C["I"] + C["we"]), 4) if (C["I"] + C["we"]) else None,
            "contractions": C["contractions"],
            "abbrev_per_1000": round(C["contractions"] * 1000.0 / words, 2) if words else None,
            "straight_quote": C["straight_quote"],
            "curly_quote": C["curly_quote"],
            "brit_our": C["brit_our"],
            "brit_ise": C["brit_ise"],
            "amer_ize": C["amer_ize"],
        }
        for k in ["kw_hashcash", "kw_bmoney", "kw_bitgold", "kw_ecash", "kw_timestamp",
                  "kw_p2p", "kw_bitcoin", "kw_bit_coin_spaced", "kw_digicash", "kw_chaum", "kw_weidai",
                  "kw_adam_back", "kw_crypto_anon", "kw_money", "kw_trust", "kw_double_spend"]:
            row[k] = C[k]
        # per-corpus presence
        row["in_cypherpunks"] = addr in authors_by_corpus.get("cypherpunks", {})
        row["in_hashcash"] = addr in authors_by_corpus.get("hashcash", {})
        row["words_cypherpunks"] = authors_by_corpus.get("cypherpunks", {}).get(addr, AuthorAcc()).counters["words"]
        row["words_hashcash"] = authors_by_corpus.get("hashcash", {}).get(addr, AuthorAcc()).counters["words"]
        rows.append(row)

    rows.sort(key=lambda r: -r["words"])

    # ------------------------------------------------------------ CSV / JSON out
    csv_fields = list(rows[0].keys()) if rows else []
    with open(os.path.join(DERIVED, "author_stats.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=csv_fields)
        w.writeheader()
        for r in rows:
            w.writerow(r)

    with open(os.path.join(DERIVED, "author_stats.json"), "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=1, ensure_ascii=False)

    with open(os.path.join(DERIVED, "message_index.csv"), "w", newline="", encoding="utf-8") as fh:
        mfields = list(msg_index[0].keys())
        w = csv.DictWriter(fh, fieldnames=mfields)
        w.writeheader()
        for r in msg_index:
            w.writerow(r)

    summary = {
        "cypherpunks_messages": total_cyp,
        "hashcash_messages": total_hc,
        "authors_total": len(rows),
        "authors_ge_1000w": sum(1 for r in rows if r["words"] >= 1000),
        "authors_ge_5000w": sum(1 for r in rows if r["words"] >= 5000),
        "authors_ge_20000w": sum(1 for r in rows if r["words"] >= 20000),
    }
    with open(os.path.join(DERIVED, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))
    print("done")


if __name__ == "__main__":
    main()
