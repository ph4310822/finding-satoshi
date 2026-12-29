#!/usr/bin/env python3
"""Extract provenance metadata (copyright/authors/dates/toolkit) from the
archives downloaded into blind-scan/batch/.

No author-name keyword searching is performed here; only project-level
copyright/licence/changelog metadata is read from the packages themselves.
"""
import json, pathlib, re, subprocess, tarfile, gzip, io, hashlib

BASE = pathlib.Path(__file__).resolve().parent / "batch"

META_RE = re.compile(r"(^|/)(copyright|copying|copying\.txt|copying\.gpl|copying\.lgpl|"
                     r"licen[cs]e(\.txt|\.md)?|authors(\.txt)?|credits|thanks)(\.txt)?$", re.I)
LOG_RE = re.compile(r"(^|/)(changelog|news|history|changes|readme|about\.cpp|about\.h)(\.txt|\.txt\.gz|\.log)?$", re.I)
SRC_EXT = {".cpp", ".cc", ".cxx", ".c", ".h", ".hpp", ".hh"}


def tar_members(path):
    if path.name.endswith(".tar.bz2"):
        tf = tarfile.open(path, "r:bz2")
    else:
        tf = tarfile.open(path, "r:gz")
    members = tf.getmembers()
    return tf, members


def read_member(tf, m, limit=20000):
    f = tf.extractfile(m)
    if f is None:
        return ""
    data = f.read(limit)
    return data.decode("utf-8", "replace")


DATE_RE = re.compile(r"(19|20)\d{2}[-/][01]?\d[-/][0-3]?\d|"
                     r"(19|20)\d{2}\s+[A-Z][a-z]{2}\s+\d{1,2}|"
                     r"[A-Z][a-z]{2}\s+[A-Z][a-z]{2}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}\s+\d{3,4}|"
                     r"\$\w+:\s*[^$]*\$")   # CVS keyword e.g. $Date: 2006/09/19 ...$


def extract_archive(path):
    tf, members = tar_members(path)
    out = {"archive": str(path.name), "members": len(members),
           "src_files": 0, "cpp_files": 0, "wx_refs": 0, "tops": sorted({m.name.split("/")[0] for m in members})[:5],
           "max_mtime": None, "copyright_snippets": [], "date_evidence": []}
    mt = 0
    for m in members:
        if m.mtime > mt:
            mt = m.mtime
    import datetime
    out["max_mtime"] = datetime.datetime.utcfromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S UTC") if mt else None

    for m in members:
        if not m.isfile():
            continue
        ext = pathlib.Path(m.name).suffix.lower()
        if ext in SRC_EXT:
            out["src_files"] += 1
            if ext in {".cpp", ".cc", ".cxx"}:
                out["cpp_files"] += 1
            if m.size < 400000:
                t = read_member(tf, m, 100000)
                out["wx_refs"] += len(re.findall(r"\bwx[A-Z]\w*", t)) + len(re.findall(r"wx/wx\.h|wx-config", t))
        if META_RE.search(m.name) and m.size < 200000:
            t = read_member(tf, m, 20000)
            lines = [l.strip() for l in t.splitlines() if re.search(r"copyright|\(c\)|©|author|maintainer|licen[cs]e|GPL", l, re.I)]
            if lines:
                out["copyright_snippets"].append({"path": m.name, "lines": lines[:14]})
        if LOG_RE.search(m.name) and m.size < 400000:
            t = read_member(tf, m, 20000)
            found = [l.strip() for l in t.splitlines() if DATE_RE.search(l)][:8]
            if found:
                out["date_evidence"].append({"path": m.name, "first_date_lines": found})
    tf.close()
    return out


def debian_copyright_from_diff(path):
    """debian/* files added by a Debian .diff.gz appear as +lines."""
    raw = gzip.open(path, "rb").read().decode("utf-8", "replace")
    blocks = {}
    cur = None
    for line in raw.splitlines():
        m = re.match(r"^\+\+\+ [^/]+/(debian/\S+)", line)
        if m:
            cur = m.group(1)
            blocks.setdefault(cur, [])
            continue
        if line.startswith("--- "):
            cur = None
            continue
        if cur and line.startswith("+"):
            blocks[cur].append(line[1:])
    return blocks


def main():
    result = {"archives": [], "debian_diff_copyright": []}
    archives = sorted(list((BASE / "filezilla").glob("*.orig.tar.gz")) +
                      list((BASE / "amule").glob("*.orig.tar.gz")) +
                      list((BASE / "amule-upstream").glob("*.tar.bz2")))
    for a in archives:
        d = extract_archive(a)
        d["project"] = "filezilla" if "filezilla" in a.name.lower() else "amule"
        h = hashlib.sha256(a.read_bytes()).hexdigest()
        d["sha256"] = h
        d["size"] = a.stat().st_size
        result["archives"].append(d)
        print(f"{a.name}: members={d['members']} src={d['src_files']} cpp={d['cpp_files']} wx={d['wx_refs']} max_mtime={d['max_mtime']}")

    for diff in sorted(list((BASE / "filezilla").glob("*.diff.gz")) + list((BASE / "amule").glob("*.diff.gz"))):
        blocks = debian_copyright_from_diff(diff)
        entry = {"diff": diff.name, "debian_files": sorted(blocks.keys())}
        for key in ("debian/copyright",):
            if key in blocks:
                txt = "\n".join(blocks[key])
                entry["copyright_text"] = txt[:4000]
        for key in ("debian/changelog",):
            if key in blocks:
                entry["changelog_head"] = "\n".join(blocks[key][:30])
        for key in ("debian/control",):
            if key in blocks:
                entry["control_head"] = "\n".join(blocks[key][:25])
        result["debian_diff_copyright"].append(entry)

    (BASE / "extracted-provenance.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print("\nwrote extracted-provenance.json")


if __name__ == "__main__":
    main()
