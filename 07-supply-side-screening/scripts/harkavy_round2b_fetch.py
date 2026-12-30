#!/usr/bin/env python3
"""
Round 2B targeted primary-source fetch for Michael Harkavy (#12):
  - CMU NetBill members.html & pubs.html (Wayback 1998)
  - Doug Tygar Berkeley publications.htm, biography.htm, research.htm (Wayback 2005 & live people.eecs)
  - Andrej Bauer Forum 2000 (https)
  - USENIX EC '98 footnode.html & EC '98 session summaries
  - USPTO / Google Patents PDF/API for US 6,076,078
"""
import json
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_harkavy_deep/round2b")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
CTX = ssl.create_default_context()


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, e.read()
    except Exception as e:
        return -1, url, str(e).encode("utf-8", "replace")


def main():
    targets = {
        "wb_netbill_members.html": "https://web.archive.org/web/19981206id_/http://www.ini.cmu.edu/netbill/members.html",
        "wb_netbill_pubs.html": "https://web.archive.org/web/19981206id_/http://www.ini.cmu.edu/netbill/pubs.html",
        "wb_tygar_pubs_2005.html": "https://web.archive.org/web/200503id_/http://www.cs.berkeley.edu/~tygar/publications.htm",
        "wb_tygar_bio_2005.html": "https://web.archive.org/web/200503id_/http://www.cs.berkeley.edu/~tygar/biography.htm",
        "wb_tygar_research_2005.html": "https://web.archive.org/web/200503id_/http://www.cs.berkeley.edu/~tygar/research.htm",
        "wb_tygar_cmu_bio_1998.html": "https://web.archive.org/web/199812id_/http://www.cs.cmu.edu/~tygar/bio.html",
        "wb_tygar_cmu_res_1998.html": "https://web.archive.org/web/199812id_/http://www.cs.cmu.edu/~tygar/research.html",
        "live_tygar_people_eecs.html": "https://people.eecs.berkeley.edu/~tygar/",
        "live_tygar_people_pubs.html": "https://people.eecs.berkeley.edu/~tygar/publications.htm",
        "andrej_forum2000_https.html": "https://www.andrej.com/forum2000/how.html",
        "andrej_forum2000_root.html": "https://www.andrej.com/forum2000/",
        "usenix_ec98_footnode.html": "https://www.usenix.org/legacy/publications/library/proceedings/ec98/full_papers/harkavy/harkavy_html/footnode.html",
        "usenix_ec98_summaries.html": "https://www.usenix.org/legacy/publications/library/proceedings/ec98/summaries/",
        "patent_us6076078_pdf.pdf": "https://patentimages.storage.googleapis.com/pdfs/US6076078.pdf",
        "usenix_ec96_camp_ps_check.html": "https://www.usenix.org/legacy/publications/library/proceedings/ec96/full_papers/camp/",
    }
    manifest = {"fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": {}}
    for fn, u in targets.items():
        st, fu, data = fetch(u)
        (OUT_DIR / fn).write_bytes(data)
        manifest["items"][fn] = {"url": u, "final_url": fu, "status": st, "bytes": len(data)}
        print(f"[{st}] {fn}: {len(data)} bytes -> {fu}", flush=True)
        time.sleep(0.2)
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print("DONE 2B", flush=True)


if __name__ == "__main__":
    main()
