#!/usr/bin/env python3
"""Build blind-scan/batch/manifest.json: consolidated provenance record for the
pre-2008 FileZilla / aMule source acquisition.

Combines:
  * download-records-raw.json   (snapshot.debian.org URLs, HTTP codes, SHA1/SHA256)
  * extracted-provenance.json   (copyright / authors / dates / toolkit evidence)
  * swh-content-lookups.json    (Software Heritage content identifiers, where present)
"""
import json, pathlib, hashlib, datetime

BASE = pathlib.Path(__file__).resolve().parent / "batch"

PACKAGE_META = {
    ("filezilla", "2.9.4+cvs20060919-1"): {
        "project": "FileZilla",
        "upstream_version": "2.9.4 (CVS snapshot, FileZilla 3 development trunk)",
        "upstream_date": "2006-09-19 (CVS checkout date encoded in Debian version)",
        "debian_version": "2.9.4+cvs20060919-1",
        "debian_upload_date": "2006-10-17 (snapshot.debian.org first_seen); debian/changelog: Tue, 19 Sep 2006",
        "upstream_author": "Tim Kosse <tim.kosse@gmx.de> (Project Leader)",
        "copyright": "Copyright (C) 2004-2006 FileZilla Development Team",
        "license": "GNU GPL v2 or later; bundled src/tinyxml (C) 2000-2002 Lee Thomason under Zlib; "
                   "src/putty derived from Simon Tatham's PuTTY (MIT-style)",
        "debian_packager": "Adam Cecile (Le_Vert) <gandalf@le-vert.net>",
        "language_toolkit": "C++ / wxWidgets (AC_INIT(FileZilla, 2.9.4, tim.kosse@gmx.de); wx-config in build system)",
        "notes": "Pre-Beta-1 FileZilla 3 development tree (the version string in configure.in is still 2.9.4). "
                 "This is the wxWidgets/C++ rewrite, not the older Win32 FileZilla 2.2.x classic client.",
        "in_window_pre2008": True,
    },
    ("filezilla", "3.0.0~beta2-4"): {
        "project": "FileZilla",
        "upstream_version": "3.0.0-beta2",
        "upstream_date": "2006-10-15/2006-10-20 (tarball max mtime 2006-10-15; NEWS: 'Beta 1 (2006-10-05)', Beta 2 entry)",
        "debian_version": "3.0.0~beta2-4",
        "debian_upload_date": "2006-10-20 (orig, snapshot first_seen); 2007-02-26 (-4 debian upload); "
                              "debian/changelog: Sun, 25 Feb 2007",
        "upstream_author": "Tim Kosse <tim.kosse@gmx.de> (Project Leader)",
        "copyright": "Copyright (C) 2004-2006 FileZilla Development Team",
        "license": "GNU GPL v2 or later; bundled src/tinyxml (C) 2000-2002 Lee Thomason under Zlib; "
                   "src/putty derived from PuTTY",
        "debian_packager": "Adam Cecile (Le_Vert) <gandalf@le-vert.net>",
        "language_toolkit": "C++ / wxWidgets (AC_INIT(FileZilla, 3.0.0-beta2, tim.kosse@gmx.de))",
        "notes": "Includes Debian security backport patch 001_CVE-2007-0317 (format string fix).",
        "in_window_pre2008": True,
    },
    ("amule", "1.2.6+rc8-4"): {
        "project": "aMule",
        "upstream_version": "1.2.6 (rc8 branch)",
        "upstream_date": "2004-12-21/22 (docs/Changelog newest entry 2004-12-21; tarball max mtime 2004-12-22)",
        "debian_version": "1.2.6+rc8-4",
        "debian_upload_date": "2005-03-12 (orig, snapshot first_seen); 2005-04-28 (-4 debian upload)",
        "upstream_author": "aMule team; aMule creator Stephane Colin (BigBob) <bigbob@meloo.com>; "
                           "lmule creator Timo Kujala; xMule lineage",
        "copyright": "Copyright (C) aMule Project; Debian copyright file: 'Upstream Author: Stephane COLIN <bigbob@meloo.com>'",
        "license": "GNU GPL v2 (docs/COPYING, docs/license.txt); bundled AMP code under LGPL",
        "debian_packager": "Julien Delange <julien@gunnm.org>",
        "language_toolkit": "C++ / wxWidgets (688 '#include <wx/...>' occurrences, 182 files)",
        "notes": "eD2k/Kademlia P2P client fork lineage lmule -> xMule -> aMule. "
                 "-4 changelog note: built against gtk1.2 on powerpc rather than wxWidgets for that arch.",
        "in_window_pre2008": True,
    },
    ("amule", "2.0.0-1"): {
        "project": "aMule",
        "upstream_version": "2.0.0",
        "upstream_date": "2005-05-01/03 (docs/Changelog 2005-05-01; tarball max mtime 2005-05-03)",
        "debian_version": "2.0.0-1",
        "debian_upload_date": "2005-05-13 (snapshot first_seen)",
        "upstream_author": "aMule team (docs/AUTHORS: maintainers Kry, deltaHF, Xaignar; creator Stephane Colin)",
        "copyright": "Copyright (C) aMule Project",
        "license": "GNU GPL v2 (docs/COPYING, docs/license.txt); bundled AMP code under LGPL",
        "debian_packager": "Julien Delange <julien@gunnm.org>",
        "language_toolkit": "C++ / wxWidgets (751 '#include <wx/...>' occurrences, 197 files)",
        "notes": "eD2k/Kademlia P2P client.",
        "in_window_pre2008": True,
    },
    ("amule", "2.1.3-1"): {
        "project": "aMule",
        "upstream_version": "2.1.3",
        "upstream_date": "2006-06-11 (docs/Changelog 'Version 2.1.3 ... 2006-06-11'; tarball max mtime 2006-06-11)",
        "debian_version": "2.1.3-1",
        "debian_upload_date": "2006-07-22 (snapshot first_seen)",
        "upstream_author": "aMule team: maintainers Angel Vidal Veiga (Kry), K. B. (deltaHF), Mikkel Schubert (Xaignar); "
                           "aMule creator Stephane Colin (BigBob); lmule creator Timo Kujala",
        "copyright": "Copyright (C) aMule Project",
        "license": "GNU GPL v2 (docs/COPYING); bundled AMP and wx-related code under LGPL",
        "debian_packager": "Julien Delange <julien@gunnm.org>; co-maintainer Adeodato Simo <dato@net.com.org.es> (2006-06-04)",
        "language_toolkit": "C++ / wxWidgets (747 '#include <wx/...>' occurrences, 215 files)",
        "notes": "Source tree content is identical to the upstream SourceForge tarball aMule-2.1.3.tar.bz2 "
                 "(same 874-file tree digest c5e22215a2204c70eef6777b6f4f84a9).",
        "in_window_pre2008": True,
    },
}

EXTRA_UPSTREAM = [
    {
        "project": "aMule",
        "file": "blind-scan/batch/amule-upstream/aMule-2.1.3.tar.bz2",
        "url": "https://downloads.sourceforge.net/project/amule/aMule/2.1.3/aMule-2.1.3.tar.bz2",
        "effective_url": "https://master.dl.sourceforge.net/project/amule/aMule/2.1.3/aMule-2.1.3.tar.bz2",
        "http": "200",
        "upstream_version": "2.1.3",
        "upstream_date": "2006-06-11",
        "sha256": "6e97e947bb7ac231b75e3b21a509a2ec0239bcd7e9dbfc6062c520a6d13b0244",
        "size": 3248530,
        "swhid": "swh:1:cnt:207d767c3fc379ac2a17de596b56641e19e22d72",
        "in_window_pre2008": True,
        "notes": "Upstream tarball (bzip2). Tree digest identical to Debian orig.tar.gz for 2.1.3.",
    },
    {
        "project": "aMule",
        "file": "blind-scan/batch/_out-of-window-2008/aMule-2.2.1.tar.bz2",
        "url": "https://downloads.sourceforge.net/project/amule/aMule/2.2.1/aMule-2.2.1.tar.bz2",
        "effective_url": "https://master.dl.sourceforge.net/project/amule/aMule/2.2.1/aMule-2.2.1.tar.bz2",
        "http": "200",
        "upstream_version": "2.2.1",
        "upstream_date": "2008-06-11/12 (docs/Changelog 2008-06-11; max mtime 2008-06-12)",
        "sha256": "c9f7a58dfcfc1b8104d9a0cebd0454a0c827dad41e54576f0b9a9eba8cf79a7d",
        "size": 4569813,
        "swhid": "swh:1:cnt:5800f1ce1f723dae0ce8c875eec5c19ac12e5594",
        "in_window_pre2008": False,
        "notes": "Retrieved for boundary verification only: released 2008-06, i.e. OUTSIDE the pre-2008 window. "
                 "Moved to _out-of-window-2008/ so the batch stays strictly pre-2008.",
    },
]


def main():
    raw = json.loads((BASE / "download-records-raw.json").read_text())
    ext = json.loads((BASE / "extracted-provenance.json").read_text())
    swh = json.loads((BASE / "swh-content-lookups.json").read_text())
    swh_by_file = {r["file"]: r for r in swh}

    archive_by_name = {a["archive"]: a for a in ext["archives"]}
    diff_meta = {d["diff"]: d for d in ext["debian_diff_copyright"]}

    files = []
    for r in raw:
        name = pathlib.Path(r["file"]).name
        meta = PACKAGE_META.get((r["project"], r["deb_version"]), {})
        rec = {
            "project": meta.get("project", r["project"]),
            "debian_version": r["deb_version"],
            "file": r["file"].split("satoshi/", 1)[-1],
            "url": r["url"],
            "http": r["http"],
            "size": r.get("size"),
            "sha256": r.get("sha256"),
            "sha1": r.get("sha1"),
            "snapshot_sha1": r["snapshot_sha1"],
            "sha1_matches_snapshot": r.get("sha1_matches_snapshot"),
            "archive_first_seen": r["first_seen_archive"],
            "source": "snapshot.debian.org",
        }
        sw = swh_by_file.get(r["file"], {})
        rec["swh_swhid"] = sw.get("swhid")
        if r["project"] == "amule" and name in archive_by_name:
            pass
        if name in archive_by_name:
            a = archive_by_name[name]
            rec["contents"] = {
                "members": a["members"], "src_files": a["src_files"], "cpp_files": a["cpp_files"],
                "wx_refs": a["wx_refs"], "max_mtime_utc": a["max_mtime"], "top_dirs": a["tops"],
            }
        if name in diff_meta or name.replace(".diff.gz", "") in diff_meta:
            pass
        files.append(rec)

    # attach upstream-author / licence metadata per debian version to every file row
    for rec in files:
        meta = PACKAGE_META.get((rec["project"].lower(), rec["debian_version"]), {})
        rec["upstream_version"] = meta.get("upstream_version")
        rec["version_date"] = meta.get("upstream_date")
        rec["copyright_author"] = {
            "upstream_author": meta.get("upstream_author"),
            "copyright": meta.get("copyright"),
            "license": meta.get("license"),
            "debian_packager": meta.get("debian_packager"),
        }
        rec["in_window_pre2008"] = meta.get("in_window_pre2008")

    manifest = {
        "generated_utc": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "purpose": "Pre-2008 FileZilla (wxWidgets/C++) and aMule (wxWidgets/C++/P2P) upstream source provenance. "
                   "No author-name/keyword searching was performed; only package provenance metadata was read.",
        "sources_used": [
            {"source": "snapshot.debian.org", "status": "primary, working",
             "detail": "Metadata API /mr/package/<pkg>/<version>/srcfiles?fileinfo=1 ; file bytes /file/<sha1>"},
            {"source": "sourceforge.net (downloads.sourceforge.net)", "status": "partial",
             "detail": "aMule upstream tarballs 2.1.3 and 2.2.1 retrieved. FileZilla project files "
                       "(FileZilla_Client/2.2.32 ...) now return HTTP 404 - upstream FileZilla archives are no longer hosted there."},
            {"source": "archive.softwareheritage.org", "status": "partial / flaky",
             "detail": "Content SHA256 lookups succeed for 3 artifacts (SWHIDs recorded). "
                       "FileZilla 2.x classic tarballs are not present; FileZilla3 SVN origin visits recorded as 'failed'. "
                       "SWH origin http://svn.osdn.net/svnroot/filezilla exists (66 visits, snapshot 3d296ff41f36201ab1776f8a6f6aecb207c0a5c6) "
                       "and https://github.com/amule-org/amule exists with 2 full visits."},
            {"source": "web.archive.org", "status": "unavailable",
             "detail": "Wayback availability API returned 'Temporarily Offline' / timed out; not used."},
        ],
        "packages": [
            {"deb_source_package": k[0], "deb_version": k[1], **v} for k, v in PACKAGE_META.items()
        ],
        "upstream_tarballs": EXTRA_UPSTREAM,
        "files": files,
        "gaps": [
            "FileZilla 2.2.x classic (Win32/wxWidgets 2.x) source: no pre-2008 copy obtained. "
            "Debian never packaged FileZilla 2.x; SourceForge project files for FileZilla_Client/2.2.32 return 404; "
            "Software Heritage has no such origin/tarball; Wayback was offline.",
            "FileZilla 3.0.x stable releases of 2007 (3.0.0 final, 3.0.5, ...): first Debian snapshot upload after "
            "3.0.0~beta2 is filezilla 3.0.7.1-1 (2008-02-22), i.e. outside the window. Pre-2008 FileZilla 3 coverage here "
            "is therefore 2.9.4+cvs20060919 (2006-09-19) and 3.0.0~beta2 (2006-10).",
            "aMule 2.2.x: first upstream 2.2.x releases are 2008 (aMule 2.2.0 ~2008-03, 2.2.1 2008-06), "
            "so pre-2008 aMule coverage stops at 2.1.3 (2006-06-11).",
        ],
    }
    out = BASE / "manifest-filezilla-amule-2008.json"
    out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print("wrote", out, "files:", len(files))


if __name__ == "__main__":
    main()
