#!/usr/bin/env python3
"""
Fast Round 2 primary-source harvester for Michael Harkavy (#12).
Targets exact high-value URLs (zero slow wildcard CDX scans):
  1. FreePatentsOnline official USPTO text for US 6,076,078 & US D394,453
  2. UC Berkeley EECS live faculty page for J. D. Tygar
  3. Direct Wayback snapshots for harkavy.com (2000, 2008), CMU NetBill (1997, 1998), Tygar CMU/Berkeley (1998, 2001, 2005)
  4. Direct USENIX EC '96 / '98 HTML & PostScript links
"""
import json
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT_DIR = Path("/Users/daniel/workspace/satoshi/07-supply-side-screening/raw/profiles/michael_harkavy_deep/round2")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
CTX = ssl.create_default_context()


def fetch_url(url, timeout=15):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as resp:
            data = resp.read()
            return resp.status, resp.geturl(), data
    except urllib.error.HTTPError as e:
        return e.code, url, e.read()
    except Exception as e:
        return -1, url, str(e).encode("utf-8", "replace")


def main():
    targets = {
        "fpo_us6076078.html": "https://www.freepatentsonline.com/6076078.html",
        "fpo_usd394453.html": "https://www.freepatentsonline.com/D394453.html",
        "fpo_search_harkavy.html": "https://www.freepatentsonline.com/result.html?query_txt=IN%2FHarkavy+AND+IN%2FMichael",
        "berkeley_eecs_tygar_live.html": "https://www2.eecs.berkeley.edu/Faculty/Homepages/tygar.html",
        "berkeley_ischool_tygar_live.html": "https://www.ischool.berkeley.edu/people/doug-tygar",
        "cmu_netbill_people_wb.html": "https://web.archive.org/web/19981205id_/http://www.ini.cmu.edu/netbill/people.html",
        "wb_harkavy_com_2000.html": "https://web.archive.org/web/20000304id_/http://www.harkavy.com/",
        "wb_harkavy_com_2008.html": "https://web.archive.org/web/20080130id_/http://www.harkavy.com/",
        "wb_cmu_tygar_1998.html": "https://web.archive.org/web/199805id_/http://www.cs.cmu.edu/~tygar/",
        "wb_berkeley_tygar_2001.html": "https://web.archive.org/web/200104id_/http://www.cs.berkeley.edu/~tygar/",
        "wb_berkeley_tygar_2005.html": "https://web.archive.org/web/200503id_/http://www.cs.berkeley.edu/~tygar/",
        "wb_cmu_netbill_1998.html": "https://web.archive.org/web/19981205id_/http://www.ini.cmu.edu/netbill/",
        "andrej_forum2000.html": "http://www.andrej.com/forum2000/how.html",
        "usenix_ec96_camp_pdf_check.html": "https://www.usenix.org/legacy/publications/library/proceedings/ec96/camp.html",
        "usenix_ec98_best_paper_check.html": "https://www.usenix.org/legacy/publications/library/proceedings/ec98/technical.html",
    }

    manifest = {"fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "items": {}}
    for fname, url in targets.items():
        status, final_url, data = fetch_url(url, timeout=15)
        (OUT_DIR / fname).write_bytes(data)
        manifest["items"][fname] = {"url": url, "final_url": final_url, "status": status, "bytes": len(data)}
        print(f"[{status}] {fname}: {len(data)} bytes -> {final_url}", flush=True)
        time.sleep(0.25)

    (OUT_DIR / "manifest_fast.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    print("ALL DONE", flush=True)


if __name__ == "__main__":
    main()
