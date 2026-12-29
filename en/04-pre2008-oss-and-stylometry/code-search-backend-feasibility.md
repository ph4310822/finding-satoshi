# Code Search Backend Feasibility Audit

Target question: **Given "code style fingerprint + era," which backends today can actually reverse-lookup a pre-2008 C++ author across massive public code repositories?**

## 0. Test Time and Verification Methodology

- **Test time**: 2026-12-22 11:50–12:15 UTC (completed within a single session; all commands were actually issued during that session).
- **Client**: `curl 8.7.1 (x86_64-apple-darwin25.0) libcurl/8.7.1 SecureTransport`, `python3 3.9.6`, `jq 1.7.1`; no API tokens / no login cookies / no browser automation.
- **Egress IP**: `43.255.119.7` (shared egress, which caused GitHub to return a 403 for "core rate limit exhausted"; see §1).
- **Verification methodology**:
  1. Record HTTP status codes, key response header fields (`x-ratelimit-*`, `cf-mitigated`, `x-vercel-mitigated`, `X-Ratelimit-*`), and the first several bytes of the response body;
  2. For "rejection" responses, distinguish between **authentication rejection** vs. **rate limiting** vs. **anti-bot challenge**, using response headers and error bodies as criteria (documented row by row in the table below);
  3. For coverage claims, prioritize empirical testing with "quantifiable queries" (e.g., `total_count` from GitHub repository search `created:<2008-01-01`) rather than citing documentation;
  4. Three backends blocked requests from the local egress IP with bot challenges; for two of them, a **single** successful payload was retrieved via the text proxy `r.jina.ai` (each case is explicitly noted as "obtained via proxy," not direct connection; the proxy itself was similarly blocked after the 2nd–3rd request).
- **Discipline**: This document records only the empirical test results from that session or verbatim excerpts from official documentation; anything that could not be verified is marked "unverified." URLs are provided for all cited documentation excerpts.

---

## 1. Master Table

| Service | Anonymous `curl` Possible? (Observed Status Code) | Required Auth / Rate Limit | Filter by Era? | Filter by Language / Path? | Regex? | Covers Pre-2008 Code? | Key Evidence URLs |
|---|---|---|---|---|---|---|---|
| **GitHub REST `/search/code`** | ❌ No. Observed `403`, body `API rate limit exceeded for 43.255.119.7`, headers `x-ratelimit-limit: 60 / x-ratelimit-resource: core / remaining: 0` → **This 403 was caused by shared IP core quota exhaustion (rate limit), not authentication rejection** | Authentication required (docs: "This endpoint requires you to authenticate and limits you to 10 requests per minute"; status code table in docs includes `401 Requires authentication`). A personal access token suffices (fine-grained PAT also works; the endpoint states "works with fine-grained access tokens", not tested separately) | ❌ No date qualifiers whatsoever (`committer-date` / `created` / `pushed` appear 0 times on the code search syntax page) | ✅ `repo:` `org:` `user:` `language:` `path:` (glob, supports `/^` anchoring) `symbol:` `content:` | Not declared for REST (no "regular expression" in the full text of the docs, **unverified**); web version declares support for `/regex/` (not tested due to login gate) | ❌ Quantifiable empirical test: `created:<2008-01-01` → `total_count=1` (sole repo: `mojombo/grit`, 2007-10-29, Ruby); `created:<2008-01-01 language:C++` → **0**; 20,386 repositories created within 2008, of which 501 are C++ | `https://api.github.com/search/repositories?q=created:%3C2008-01-01` , `https://docs.github.com/en/rest/search/search` , `https://docs.github.com/en/search-github/github-code-search/about-github-code-search` |
| **GitHub Web Code Search** | ⚠️ `GET https://github.com/search?q=CDataStream&type=code` → `200`, but embedded page payload has `"logged_in":false,"results":[],"result_count":0`, with visible text `Sign in to search code on GitHub` → **login gate** | Must be logged into a GitHub account | ❌ Same as REST | ✅ Same as REST (including `is:archived` `is:fork` `is:vendored` `is:generated`) | ✅ Docs declare `/.../` (not empirically tested) | ❌ Same as REST (index aligns with repository existence) | Same as above; `https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax` |
| **grep.app** | ⚠️ Direct connections all blocked: `/api/search?q=...`, `/search?q=...`, and even `/robots.txt` all returned `429`, header `x-vercel-mitigated: challenge`, body `{"error":{"code":"challenge","message":"This request requires a challenge to be completed."}}` / HTML `Vercel Security Checkpoint … We're verifying your browser`. Switching to a browser UA + full `sec-ch-ua`/`Sec-Fetch-*` + HTTP/1.1 still returned `429` → **anti-bot challenge, not API quota** (no `RateLimit`/`Retry-After` headers) | No public key mechanism; relies on passing a JS/WASM challenge. Third-party proxy `r.jina.ai` succeeded on the 1st request and likewise got `429` on the 2nd–3rd requests → extremely low challenge threshold | ❌ None (no time-dimension fields in response) | ✅ Response includes `facets: {path, repo, lang}`; `filter[lang][0]=` parameter **unverified** (that request was blocked by 429) | **Unverified** (`regexp=true` request was blocked by 429) | ⚠️ Partial coverage: successful payload obtained via proxy shows `wxHandleFatalExceptions` → `total=39`, with repo facets including `wxWidgets/wxWidgets`, `amule-project/amule`, `audacity/audacity` (older projects with mirrors on GitHub); `DCPlusPlus::getInstance` → `total=0` (DC++ mirrors on GitHub have only 0–3 stars) | `https://grep.app/api/search?q=CDataStream` (direct connection 429) |
| **searchcode.com** | ❌ Legacy endpoint is dead: `/api/codesearch_I/?q=CDataStream` → `404`, body `404 page not found` (both `searchcode.com` and `api.searchcode.com` hosts returned 404). Homepage `https://searchcode.com/` → `200` (new site) | New API **usable anonymously**: `POST https://api.searchcode.com/api/v1/code_search?client=audit`, observed `200`. However, **one request only searches a single repository** (OpenAPI: `repository` "Required. There is no cross-repository or global search"); cross-repository search requires self-hosted Enterprise | ❌ | ❌ Only `code_filter` within a single repository (only-code/strings/comments/declarations/usages), path-agnostic | ✅ Docs state support for `/pattern/`, `OR`, `NOT`, `term~1` (not individually tested in this session) | ❌ Global index no longer exists; can only search after cloning repositories one by one, so "pre-2008 repositories" depends on which git URLs you provide | `https://searchcode.com/llms.txt` , `https://searchcode.com/openapi.json` , `https://searchcode.com/api/codesearch_I/?q=CDataStream` |
| **Sourcegraph (sourcegraph.com public instance)** | ✅ Usable anonymously: `GET /.api/search/stream?...` → `200 text/event-stream`; `POST /.api/graphql` → `200` (returned `resultCount:1`). 5 consecutive anonymous queries all returned `200` | Usable anonymously; no quota headers observed | ⚠️ **Empirically ineffective**: `repo:has.commit.after(2025-01-01)` works (returns repositories); whereas `repo:has.commit.before(2010-01-01)`, `before(2020-01-01)`, and `before(2008-01-01)` all returned `alert: No repositories found`, failing to match even `repo:^github\.com/wxWidgets/wxWidgets$` which was confirmed to be indexed → **cannot perform "upper-bound era" filtering** | ✅ `lang:C++`, `file:\.cpp$`, `path:`, `repo:^…$` | ✅ `patterntype:regexp /…/` empirically matched (`file:\.cpp$ /if \([a-zA-Z_]+\)\{?$/` → `bkaradzic/bgfx`) | ⚠️ Covers **older projects migrated to GitHub** (wxWidgets had matches); public instance excludes archived repos and forks by default (`filters` event: `archived:yes count 31574`, `fork:yes count 282`, `skipped` includes `excluded-archive`/`repository-fork`); non-GitHub legacy repositories are absent | `https://sourcegraph.com/.api/search/stream?q=context:global+CDataStream+count:5&v=V3&t=keyword` |
| **Debian codesearch (codesearch.debian.net)** | ✅ Usable anonymously: `/` `200`, `/search?q=…` `200`, `/grep?q=CDataStream` `200` (`# 286 results in 7 packages (searched 0.00 GB in 0.01s); showing 25`), `/api/v1/search?q=CDataStream` `200` (286 JSON entries, 104,990 bytes) | Anonymous with optional API key (`x-dcs-apikey` header, `https://codesearch.debian.net/apikeys/`); FAQ explicitly reserves the right to rate-limit batch/AI workloads and recommends self-hosting an instance (~1 USD/hour, import takes ~1 hour). Since 2026-11 there is a speedbump: single queries exceeding 10 seconds are interrupted with a continuation token issued (applies to the API as well) | ❌ **Only indexes sid (current unstable)**; FAQ verbatim: "Currently, DCS indexes sid only." Does not include historical archived versions | ✅ `filetype:c` / `filetype:c++` / `package:`(`pkg:`) / `path:`, all negatable | ✅ RE2 regex (`regexp=1` or `literal=0`); requires at least 3 consecutive characters (trigram) | ❌ Only contains "packages still alive in current Debian" (~18,000 source packages, 140 GiB), not a 2008 snapshot | `https://codesearch.debian.net/faq` , `https://codesearch.debian.net/openapi2.yaml` , `https://codesearch.debian.net/grep` |
| **Software Heritage API** | ✅ Usable anonymously: `/api/1/origin/search/sourceforge.net/?limit=100` → `200`; `/api/1/stat/counters/` → `200` | **No key mechanism, hard rate limit of 10 requests/minute**: empirically tested within the same minute, starting after the 10th `origin/search` request it began returning `429` (previous 4 + burst of 6 all returned 200), headers `X-Ratelimit-Limit: 10`, `X-Ratelimit-Remaining: 0`, body `{"exception":"Throttled","reason":"Request was throttled. Expected available in 48 seconds."}` | ⚠️ Can only filter indirectly by enumerating origin URLs via regex + fetching each revision's `date` one by one (observed SF CVS revision `date: 2003-06-15`); **no** endpoint to search content by date | ❌ No content search; `content/language/` and `content/filetype/` can only fetch metadata for **already known objects**, not search | `origin/search/<pattern>/` **is a URL regex** (`^https://code.google.com/p/d` matched 3 entries, `^…/p/dcplusplus` matched 0 entries); docs state "urls contain a provided string pattern" | ✅ Extremely broad coverage including **non-GitHub legacy repositories**: the first entry of `origin/search/sourceforge.net/` is `rsync://a.cvs.sourceforge.net/cvsroot/sforce/sourceforge`; `gna.org`, `code.google.com` (`code.google.com/p/bocas/`), `berlios.de`, and `alioth.debian.org` all had matches | `https://archive.softwareheritage.org/api/1/origin/search/sourceforge.net/` , `https://archive.softwareheritage.org/api/1/stat/counters/` |
| **Google Code Archive** | ⚠️ Partially usable anonymously: `https://code.google.com/archive/` → `200` (2,438-byte JS shell, same shell for any path); `…/v2/code.google.com/agenda/project.json` → `200`; `…-source/v2/code.google.com/agenda/source-archive.zip` → `200` (116,592 bytes, contains `.svn` directory); however, `downloads.json` / `downloads-page-1.json` → `403 AccessDenied`; bucket list → `401 storage.objects.list` | No authentication needed to download bucket objects; **listing/enumerating manifests requires GCS list permission (unavailable anonymously)** | ❌ No search endpoint whatsoever; `/archive/search?q=…` with `Accept: application/json`, `X-Requested-With`, or `.json` suffix all only return the same HTML shell | ❌ | ❌ | ⚠️ Can be determined per project (if `source-archive.zip` exists, source code can be retrieved, though **only the final state**, with no history and no commit dates), **no full manifest** | `https://storage.googleapis.com/google-code-archive/v2/code.google.com/agenda/project.json` |
| **SourceForge** | ⚠️ Unstable: `/rest/p/dcplusplus` → `403` + header `cf-mitigated: challenge` + page `Just a moment...` (Cloudflare challenge, blocked for both UAs); `/projects/dcplusplus/files/` with `UA=Mozilla/5.0 (Windows NT 10.0…)` → `200` (108,707 bytes), switching to Linux UA → `403`, switching to `UA=curl/8.7.1` → `200` (913,888 bytes) | API requires passing Cloudflare (no public token mechanism); downloads require no authentication | ❌ Files pages do not provide search "by date" (only directory structure); `svn code.sf.net` can be read anonymously | ❌ No content/language filtering | ❌ | ✅ Legacy project archive completeness empirically passed: 2001 DC++ source tarball is downloadable—`downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip` → `200`, 76,328 bytes, file dates inside zip `11-22-2001`, containing `client/DCClient.cpp`, etc. | `https://downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip` , `https://svn.code.sf.net/p/tortoisesvn/code/trunk/` |
| **Internet Archive** | ⚠️ Usable but flaky: CDX returned `200` with JSON lines normally; repeated retries of the same command encountered `503` 4 times, page title `Internet Archive: Temporarily Offline` | No authentication required | ⚠️ CDX has capture timestamps, but those are **crawl times**, not the code's era | ❌ | ❌ | ⚠️ Can only retrieve "webpages/download links from back then"; whether the source code itself is available depends on whether the file was stored as an archived object at the time (most downloaded binaries were not stored) | `http://web.archive.org/cdx/search/cdx?url=downloads.sourceforge.net/project/dcplusplus/*&limit=10&output=json&collapse=urlkey&fl=original,timestamp,statuscode,mimetype,length` |
| **Open Hub (formerly Ohloh)** | ❌ Both `/p/dcplusplus` and `/api/v1/projects.json` returned `403`, page `Just a moment...` (Cloudflare challenge); also `403` via `r.jina.ai` proxy | Cannot be accessed anonymously; whether a usable API exists is **unverified** | Unverified | Unverified | Unverified | Unverified (page unreachable) | `https://www.openhub.net/p/dcplusplus` |
| **Freecode** | ❌ `http://freecode.com/` → 302 to `https://sourceforge.net/directory/development/development/` → `403` | Defunct | — | — | — | — | `http://freecode.com/` |
| **GH Archive** | ✅ `https://data.gharchive.org/2026-12-01-0.json.gz` → `200` (3,437,453 bytes); `2011-02-12-0.json.gz` → `200`; `2011-02-11-0.json.gz` → `404` | No authentication required | ⚠️ Data starts at 2011-02-12; **no 2008 events** | ❌ | ❌ | ❌ Event stream only contains repo/commit/person metadata, **no file contents** | `https://data.gharchive.org/2011-02-12-0.json.gz` |
| **BigQuery Public Datasets** | ❌ Cannot be curled anonymously (requires GCP account + project) | Requires a Google Cloud project; docs: first 1 TB of queries per project per month is free, billing must be enabled beyond that | Unverified | Unverified | Unverified | Unverified. Additionally: on the public datasets index page `cloud.google.com/bigquery/public-data`, **only `github_nested` / `github_timeline` (from 2012 onward) are listed**; no `github_repos` (code snapshot dataset) entry was found on that page | `https://cloud.google.com/bigquery/public-data` |

---

## 2. GitHub

### What It Can Do

- **Repository metadata search can be quantified anonymously** (rate limit: 10 requests/minute; observed headers `x-ratelimit-limit: 10`, `x-ratelimit-resource: search`):

```bash
# Observed output (2026-12-22)
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01&per_page=1"
# => total_count=1; items[0] = mojombo/grit, created_at=2007-10-29T14:37:16Z, Ruby, 2046 stars
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01%20language:C%2B%2B&per_page=1"
# => total_count=0
curl -s "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31&per_page=1"
# => total_count=20386
curl -s "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31%20language:C%2B%2B&per_page=1"
# => total_count=501
```

These results serve as a direct order-of-magnitude criterion for whether the "GitHub clone approach is useful": **across all of GitHub, there is only 1 repository created before 2008-01-01 (Ruby), and 0 in C++**. Therefore, repositories "born before 2008 and never migrated after 2008" account for a tiny fraction on GitHub (against a denominator of 20,386 repositories for the entire year 2008, of which 501 are C++); to cover pre-2008 code, what the `git clone` approach actually retrieves is essentially "copies migrated onto GitHub later," not the original hosting from that era.

- **Capability boundaries of code search (verbatim from official documentation)**:
  - REST `/search/code`: "This endpoint requires you to authenticate and limits you to 10 requests per minute."; considerations: `Only the default branch is considered`, `Only files smaller than 384 KB are searchable`, `You must always include at least one search term`.
  - Web version limits (stricter): excludes vendored/generated code, empty files, and **>350 KiB** files; **lines >1,024 characters are truncated**; excludes binaries; UTF-8 only; oversized repositories may not be indexed; **result cap of 100 results (5 pages)**; **sorting not supported**; query length cap of 1,000 characters.
  - Search qualifiers verified via testing (syntax page): `repo:` `language:` `path:` (glob, `/` prefix-anchored) `symbol:` `content:` `is:` (`archived`/`fork`/`vendored`/`generated`). **There are no date qualifiers whatsoever**—`committer-date`, `created`, and `pushed` appear 0 times in the page text. In other words, "searching only pre-2008 code" has **no** server-side filtering capability on GitHub.

### What It Cannot Do

- Cannot call `/search/code` anonymously: the documentation requires authentication. The 403 captured in this test is **not** evidence of an authentication rejection (headers `x-ratelimit-resource: core`, `limit 60`, `used 60` indicate that the shared egress IP's one-hour core quota was exhausted by traffic outside this machine); thus, the conclusion that "authentication is required" comes from the official documentation (status code table `401 Requires authentication` + the exact phrase "requires you to authenticate"), not from an observed 401 in this test.
- Cannot filter code search results by commit date / author date (no such qualifier exists).
- Cannot retrieve results anonymously directly from web code search (payload `logged_in:false, results:[], result_count:0`).
- Regex support at the REST layer is undocumented (the documentation contains no mention of "regular expression"), **unverified**; do not assume it is available.
- "Fork inclusion/exclusion": the documentation only provides `is:fork` (restricting to forked repositories) and does not state that forks are excluded by default; **default behavior is unverified**.

### Reusable Commands

```bash
# Repository age census (anonymous, 10/min)
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01&per_page=1" | jq '.total_count'
curl -s -D - -o /dev/null "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31%20language:C%2B%2B&per_page=1" | grep -i x-ratelimit

# Code search (requires token; untested, example constructed per official documentation)
curl -s -H "Authorization: Bearer $GITHUB_TOKEN" -H "Accept: application/vnd.github+json" \
  "https://api.github.com/search/code?q=CDataStream+in:file+language:cpp+path:src/"
```

---

## 3. grep.app

### What It Can Do (Conclusion: Cannot Be Automated from Local Egress)

- Direct connections to `/api/search?q=CDataStream`, `/search?q=CDataStream`, and `/robots.txt` all return `429`:
  - Headers: `server: Vercel`, `x-vercel-mitigated: challenge`, `x-vercel-challenge-token: …`;
  - JSON body: `{"error":{"code":"challenge","message":"This request requires a challenge to be completed.","id":"hkg1::…"}}`;
  - HTML body: `<title>Vercel Security Checkpoint</title> … We're verifying your browser`, with an embedded JS/WASM challenge (such as `/api/v1/challenge.min.js`).
- Switching to a browser UA (Chrome 131), adding `sec-ch-ua`, `Sec-Fetch-Mode/Dest`, `Referer: https://grep.app/`, and forcing HTTP/1.1 → **still 429**.
- **Diagnostic conclusion**: This is **bot mitigation**, not "API quota exhaustion"—there are no `Retry-After`/`RateLimit-*` headers, the error code is `challenge`, and even `robots.txt` is blocked in the same way. The third-party text proxy `r.jina.ai` succeeded on the 1st request and also received 429 on the 2nd–3rd requests → the challenge triggers almost immediately on a single IP.

### Index Scope (One Successful Payload Fetched via Proxy, 2026-12-22)

```bash
# Direct connection always returns 429; below is the response for the same URL fetched via text proxy
curl -s "https://r.jina.ai/https://grep.app/api/search?q=CDataStream"
```

Observed fields:

- `hits.total = 1198`, `time = 181` (ms), response includes `facets: {path, repo, lang}`;
- Top entries in `facets.lang.buckets`: `C++ / Java / Python / Markdown / Text / JSON / C# / Go`;
- `facets.repo.buckets` includes `zcash/zcash`, `BTCGPU/BTCGPU`, `bitcoin-sv/bitcoin-sv`, `apache/impala` … (i.e., a distribution of "high-star repositories on GitHub").

Two comparative test queries for legacy repository coverage (likewise via proxy):

| Query | Result | Interpretation |
|---|---|---|
| `q=wxHandleFatalExceptions` | `total=39`, repo facet includes `wxWidgets/wxWidgets`, `amule-project/amule`, `audacity/audacity`, `VerySleepy/verysleepy` | Legacy projects **that have mainstream GitHub mirrors**, such as wxWidgets (founded in the 1990s) and aMule (since 2002), are in the index |
| `q=DCPlusPlus::getInstance` | `total=0`, `facets` empty | DC++ (from 2001) only has small mirrors with 0–3 stars on GitHub (`search/repositories?q=dcplusplus` observed total=17, max star=10), so it is **outside the index** |

### What It Cannot Do

- Cannot be automated with curl (no token-based entry point, only a JS/WASM challenge).
- **Unverified**: `filter[lang][0]=`, regex toggle (`regexp=true`), pagination cap, and whether there is a hard server-side rate limit value—all corresponding requests were blocked by 429.
- No chronological dimension: `time` in the response is query latency (milliseconds), not code timestamp; facets only include path/repo/lang, with **no commit timestamp or repository creation timestamp**.

---

## 4. searchcode.com

### Observed Test Procedure

```bash
curl -s -o /dev/null -w "%{http_code}\n" "https://searchcode.com/api/codesearch_I/?q=CDataStream"      # 404
curl -s "https://searchcode.com/api/codesearch_I/?q=CDataStream"                                        # 404 page not found
curl -s -o /dev/null -w "%{http_code}\n" "https://api.searchcode.com/api/codesearch_I/?q=test"          # 404
curl -s -o /dev/null -w "%{http_code}\n" "https://searchcode.com/"                                      # 200 (new site)
```

### Conclusion

- The old global index API `/api/codesearch_I/` **has been retired**: both hosts return `404` (`text/plain`, body `404 page not found`). The site itself is still up, but the product has changed.
- The new service's self-description (verbatim from `https://searchcode.com/llms.txt`): "Search, analyse and retrieve code from a public Git repository. The hosted service works on **one repository per request**. …**For cross-repository applications see Enterprise.**"; the `repository` field description in OpenAPI: "Full git URL of ONE public remote repository … Required. **There is no cross-repository or global search**: this API analyses one repository per call, cloning it on demand. Wildcards and placeholders ('*', 'all', 'global', a bare host like 'github.com') are rejected".
- Usable anonymously (no key required), empirically tested:

```bash
curl -s -X POST "https://api.searchcode.com/api/v1/code_search?client=audit" \
  -H "Content-Type: application/json" \
  -d '{"repository":"https://github.com/redis/redis","query":"createStringObject","max_results":2,"snippet_mode":"summary"}'
# 200, took 2.83s, returned {"commit_sha":"a4bb3543…","total_matches":240,"results_returned":2,"has_more":true,
#   "results":[{"file":"src/server.c","language":"C","matches_in_file":68, ...}]}
# When repository is missing: 400 {"error":{"code":"invalid_params","message":"repository URL must not be empty"}}
```

### What It Cannot Do

- It can no longer perform cross-repository stylometric search over "massive public codebases"; it is now an "AI code analysis tool / enterprise self-hosted index".
- The new API has no language, path, or date/era filter parameters (the only OpenAPI parameters are `query`/`repository`/`case_sensitive`/`code_filter`/`context_lines`/`include_all_dirs`/`max_matches_per_file`/`max_results`/`offset`/`snippet_mode`).

---

## 5. Sourcegraph Public Instance (sourcegraph.com)

### What It Can Do (Usable Anonymously, Empirically Tested)

```bash
curl -s -H "Accept: text/event-stream" \
  "https://sourcegraph.com/.api/search/stream?q=$(python3 -c "import urllib.parse;print(urllib.parse.quote('context:global CDataStream count:5'))")&v=V3&t=keyword"
# 200 text/event-stream; SSE event sequence: filters → progress×N → matches → done
# Empirically matched: github.com/o-gs/dji-firmware-tools, github.com/Bitcoin-Efficient/Bitcoin-Efficient
# filters event: archived:yes count=31574, fork:yes count=282
# progress event skipped: [{"reason":"repository-fork"…},{"reason":"excluded-archive"…}], ending with "shard-match-limit"
```

- **GraphQL is also usable anonymously**: `POST https://sourcegraph.com/.api/graphql` → `200`, `{"data":{"search":{"results":{"resultCount":1}}}}`.
- **Regex search works**: `context:global lang:C++ patterntype:regexp file:\.cpp$ /if \([a-zA-Z_]+\)\{?$/ count:2` → matched `github.com/bkaradzic/bgfx`.
- **Repository enumeration**: `type:repo . count:5000` → returned 5,000 results in 2.8 s (`skipped: shard-match-limit`); `count:all` did not finish within 60 seconds (timed out), so **the total index size cannot be measured anonymously**.
- **Legacy project coverage**: `repo:^github\.com/wxWidgets/wxWidgets$ . count:1` → 1 match (indicating that wxWidgets, started in 1992, is in the index).

### What It Cannot Do (Critical)

- **"Upper-bound date" filtering failed in empirical testing**. On the same repository:

| Query | Empirical Result |
|---|---|
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2020-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2010-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2008-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.after(2008-01-01) . count:1` | 1 match |
| `context:global repo:has.commit.after(2025-01-01) file:\.cpp$ Count: count:2` | Matched `lllyasviel/stable-diffusion-webui-forge` |

That is, the `has.commit.after` syntax is accepted and takes effect, whereas the `has.commit.before` syntax is accepted but consistently returns an empty set → **it cannot be used to truncate the search space to pre-2008**.
- The public instance excludes archived repositories (31,574) and forks (282) by default; `archived:yes fork:yes` must be added explicitly (the suggested value from the `filters` event).
- The corpus scope consists of **repositories on GitHub**; major pre-2008 hosting platforms such as SourceForge CVS / Google Code are not included (it has not been verified whether individual mirrors exist).

---

## 6. Debian codesearch (codesearch.debian.net)

### What It Can Do (Usable Anonymously, Empirically Tested)

```bash
# Plain-text endpoint (officially recommended for scripts/agents)
curl -s "https://codesearch.debian.net/grep?q=CDataStream"
# => # 286 results in 7 packages (searched 0.00 GB in 0.01s); showing 25
#    libpdfbox2-java_2.0.37-1/…/TTCDataStream.java:28: class TTCDataStream extends TTFDataStream …

# Keyword + language filter
curl -s "https://codesearch.debian.net/grep?q=CDataStream+filetype:c%2B%2B&limit=3"
# => # 262 results in 2 packages (searched 0.00 GB in 0.00s); showing 3
#    litecoin_0.21.4-1/src/test/fuzz/deserialize.cpp:49: CDataStream Serialize(…)

# JSON API
curl -s "https://codesearch.debian.net/api/v1/search?q=CDataStream"
# => 200, 286 records, each containing package/path/line/context/context_before/context_after
```

- Query syntax (calling `/grep` with no parameters returns usage directly; the FAQ has the same documentation): `filetype:c` (`c++` is valid), `package:REGEXP` (`pkg:`, without version numbers), `path:REGEXP`, all of which can be negated; keywords and search terms are separated by spaces; regex mode uses `regexp=1` (on the HTML page it is `literal=0`), using the RE2 regex dialect; at least 3 consecutive characters are required or else `Empty index query` is returned; literal search is case-sensitive, and `(?i)` is used for case-insensitive matching.
- API key: the `x-dcs-apikey` header is optional, obtained from `https://codesearch.debian.net/apikeys/` (subject to "per-key rate limits"). OpenAPI: `https://codesearch.debian.net/openapi2.yaml`.
- The "speedbump" since 2026-11: expensive queries are cut off after 10 seconds and require retrying with a continuation token (stated in the FAQ, which explicitly notes "This affects the API, too"). In an empirical test of a broad regex `if\([a-zA-Z_]+\)\s*$` + `filetype=c++`, `/api/v1/search` continuously streamed **27,656,192 bytes** of results within 25 seconds before being cut off on my end (`curl` exit code 28), without hitting a result count cap—meaning **single-query result volume is unbounded, and the cost ceiling is enforced by the server-side 10-second speedbump**.

### What It Cannot Do

- **Only sid (current unstable) is indexed**. As the FAQ states verbatim: "Currently, DCS indexes sid only." Therefore it cannot provide the 2008 state of Debian source code.
- Corpus size: the FAQ states verbatim "about 18000 packages with 140 GiB of source code", main only.
- No date/era filtering and no comparison across historical versions.
- Explicitly unfriendly toward bulk/AI workloads (the FAQ has a dedicated entry on this); large-scale jobs require hosting your own instance.

### Relationship with snapshot.debian.org (Empirically Tested)

- `snapshot.debian.org` is a **repository of historically archived files and metadata** without a code search interface; `codesearch.debian.net` is **content search targeting only the current sid**. The two are complementary and cannot substitute for each other.
- Empirically verified that historical source packages are downloadable (including pre-2008):

```bash
curl -s "http://snapshot.debian.org/package/wxwidgets2.6/"            # 200, lists versions 2.6.1.1 / 2.6.1.2-0.1 / … / 2.6.3.2.2-6
curl -s "http://snapshot.debian.org/package/wxwidgets2.6/2.6.1.2-0.1/" # 200, page shows:
#   wxwidgets2.6_2.6.1.2-0.1.tar.gz  Seen in debian on 2006-04-10 00:00:00  Size: 14926741
curl -sI "http://snapshot.debian.org/archive/debian/20060410T000000Z/pool/main/w/wxwidgets2.6/wxwidgets2.6_2.6.1.2-0.1.tar.gz"
# => HTTP/1.1 302 FOUND (downloadable)
```

---

## 7. Software Heritage

### What It Can Do

1. **Enumerate origins by URL regex** (not by content):

```bash
curl -s "https://archive.softwareheritage.org/api/1/origin/search/sourceforge.net/?limit=100"
# 200; n=100; first entry rsync://a.cvs.sourceforge.net/cvsroot/sforce/sourceforge
# Response header Link: <…?limit=100&page_token=…>; rel="next"  —— pagination relies on page_token, no total
# Regex must be URL-encoded before placing into the path segment (the encoded form is what was actually executed here)
PAT=$(python3 -c "import urllib.parse;print(urllib.parse.quote('^https://code.google.com/p/d',safe=''))")
curl -s "https://archive.softwareheritage.org/api/1/origin/search/$PAT/?limit=3"
# 200; matched 3 entries including code.google.com/p/dexmaker/ (proving the parameter is a regex; the unanchored version only matched literally)
```

Coverage probing (empirically tested, all 200): `sourceforge.net` (hit CVS rsync endpoints), `gna.org`, `code.google.com`, `berlios.de`, `alioth.debian.org`, `github.com`. Note that these are URL hit counts, not coverage rates.

2. **Fetch dated facts by object**: SF CVS origin `rsync://a.cvs.sourceforge.net/cvsroot/ummitechess/SourceForge` → `origin/…/get/` returns `"visit_types":["cvs"]`; `visits` has only 3 entries (2023-04-18 / 2023-05-05 / 2025-03-19, all `full`, `visit/latest` is visit 3, 2025-03-19, `type: cvs`); however, its snapshot HEAD revision `cb2ef6d2…` empirically showed `date: 2003-06-15T19:57:36+00:00`, `type: cvs` → **historical commit dates from the CVS side are preserved in SWH** (this is key to the usability of "era/dating"; note that the visits themselves only have 3 records starting from 2023).

3. **Fetch tarballs (empirically tested throughput)**:

```bash
# Directory → flat bundle, immediately ready
curl -s -X POST "https://archive.softwareheritage.org/api/1/vault/flat/swh:1:dir:9719ac655e04fce3bd35c10cb197eaae245d7deb/"
# 200, 0.94s: {"fetch_url":"…/vault/flat/swh:1:dir:9719ac…/raw/","status":"done", …}
# Downloading 37,003 bytes took 2.22s; 18 entries inside tar: UmmiteChess/{UmmiteChess.cpp,.h,UmmiteChessDlg.cpp,.h,UmmiteChess.vcproj,stdafx.cpp,…},
# File header is BEGIN_MESSAGE_MAP(CUmmiteChessApp, CWinApp), i.e., an MFC/Visual Studio project
```

- **revisions cannot use flat**: `POST /api/1/vault/flat/swh:1:rev:083d5055…` → `400 {"exception":"BadInputExc","reason":"Only directories can be cooked as 'flat' bundles. Use /api/1/vault/gitfast/ to cook revisions"}`. To get history (with commit dates), `/api/1/vault/gitfast/` must be used (the endpoint exists; the full workflow was not run in this test).

4. **Scale (empirically tested via `/api/1/stat/counters/`)**: `origin 467,992,727`, `revision 6,550,171,135`, `content 32,113,760,737`, `snapshot 430,690,123`.

### What It Cannot Do (Critical)

- **No content/full-text search**. Empirically tested: `/api/1/content/search/?q=CDataStream` → `404`, `/api/1/content/?q=…` → `404`; in the official API directory (`https://archive.softwareheritage.org/api/1/`), the only search-related endpoints are:
  - `origin/search/` — documentation: "Search for software **origins whose urls** contain a provided string pattern" (by URL, not by content);
  - `origin/metadata-search/` — "Search for software origins whose **metadata** (JSON-LD/CodeMeta) match…" (metadata, not by content).
  Therefore, "searching across the entire repository using stylometry" on the SWH side requires downloading the data yourself + local grep; there is no other way.
- **Hard rate limit of 10 requests/minute** (empirically tested: within the same minute, `origin/search` started returning 429 after the 10th request—the first 4 requests + the first 6 in a burst all returned 200, followed by 6 consecutive 429s; header `X-Ratelimit-Limit: 10`; body `{"exception":"Throttled","reason":"Request was throttled. Expected available in 48 seconds."}`). There is also no endpoint in the API directory to "apply for a key / increase quota".
- **Throughput arithmetic** (arithmetic deduction based on empirically measured rate limits, not a single measured value): for one candidate origin, going from enumeration to obtaining files requires at least `origin → visit/latest → snapshot → revision → vault/flat(POST) → raw download`, roughly 4–6 API calls plus 1 download → at 10 req/min, that is roughly **100–150 origins/hour**, or about 2.4–3.6 thousand/day/client. Compared to the total of 468 million origins, traversing the entire archive at the API level is infeasible → one must use the full datasets in §10.

### Division of Labor with the Internet Archive

- SWH: stores **objects** according to git/CVS/SVN semantics (revisions carry commit dates, directories/contents are deduplicated by hash) and can produce gitfast/flat bundles; does not provide full-text search.
- IA: stores **web pages and crawl records** by URL (CDX + Wayback), allowing reconstruction of "what a given SF project page/download link looked like in 2005", but does not guarantee storing the source code archives themselves (most download binaries were not captured).
- Empirical cross-verification: for the same DC++ project, IA can provide a 2005-11 mirror page (`x-archive-orig-date: Sun, 01 Jan 2006 01:54:00 GMT`), whereas the source code package itself is fetched directly from the SourceForge download area/`downloads.sourceforge.net` (empirically tested 76,328-byte zip, see §9); on the SWH side, the same project has CVS origins like `rsync://a.cvs.sourceforge.net/cvsroot/...`.

---

## 8. Google Code Archive

### What It Can Do

- Site is still up: `https://code.google.com/archive/` → `200` (Angular shell, 2,438 bytes; `/archive/agenda`, `/archive/search?q=…`, and `/archive/search.json` all return the same shell, unchanged even when adding `Accept: application/json` / `X-Requested-With`).
- **Single-project metadata can be fetched anonymously**:

```bash
curl -s "https://storage.googleapis.com/google-code-archive/v2/code.google.com/agenda/project.json"
# 200, {"domain":"code.google.com","name":"agenda","summary":"Agenda pour MDoc", … "license":"gpl3", …}
```

- **Final-state source code archives can be downloaded anonymously** (empirically tested to include `.svn` metadata directories, though only as a working copy, not full history):

```bash
curl -sI "https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/agenda/source-archive.zip"
# HTTP/2 200, content-length: 116592
curl -s -o agenda.zip "…/source-archive.zip" && unzip -l agenda.zip
# Contains agenda/branches/.svn/entries, .svn/text-base/ … (final state + SVN working copy metadata)
```

### What It Cannot Do

- **No full manifest available for anonymous enumeration**: listing bucket objects `https://storage.googleapis.com/storage/v1/b/google-code-archive/o?prefix=v2/code.google.com/agenda/` → `401` ("Anonymous caller does not have storage.objects.list access"); the site's JS uses **object get** rather than list (`storage/v1/b/google-code-archive/o/v2%2F:domain%2F:project%2Fproject.json?alt=media`).
- **`downloads.json` / `downloads-page-1.json` return 403 anonymously** (`AccessDenied`, "Anonymous caller does not have storage.objects.get access") — viewing a project's historical attachment list requires another route.
- No date filtering, no language filtering, and no content search.
- The archive only contains "the project state at shutdown (2016)", without commit history → even if source code is obtained, **it is impossible to confirm whether a piece of code was written before 2008** (one can only rely on indirect clues such as old copyright years in file contents, coding style, `.svn` remnants, etc.).
- Third-party bulk archive: the `archiveteam_googlecode` item on IA only has 7 files (`.torrent` + metadata); **the bulk data is in torrent form**, not a file collection that can be directly pulled via HTTP.

---

## 9. SourceForge

### Empirical Test (An Example of Old Project Archive Completeness)

```bash
# File browser pages behave inconsistently across different UAs (Cloudflare challenge):
curl -sL -o f.html -w "%{http_code}\n" -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" \
  "https://sourceforge.net/projects/dcplusplus/files/"        # 200, 108707 bytes
curl -sL -o f2.html -w "%{http_code}\n" -A "curl/8.7.1" \
  "https://sourceforge.net/projects/dcplusplus/files/OldFiles/"  # 200, 913888 bytes
# This page enumerates 873 paths, including DCPlusPlus-0.01-src.zip, DCPlusPlus-0.02-src.zip …

# Directly fetch the 2001 source archive (verified working)
curl -sL -o dc002.zip -w "%{http_code} %{size_download} %{url_effective}\n" -A "curl/8.7.1" \
  "https://downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip"
# 200 76328 https://master.dl.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip?…
unzip -l dc002.zip | head
# 2001-11-22 21:45  ChangeLog.txt
# 2001-11-21 18:33  client/DCClient.cpp / client/DCClient.h / client/HttpConnection.cpp …
```

- **REST API blocked by Cloudflare**: `https://sourceforge.net/rest/p/dcplusplus` → `403`, header `cf-mitigated: challenge`, body `Just a moment...`; changing UA still returns 403.
- **SVN read-only anonymous access works (verified at the HTTP layer)**: `https://svn.code.sf.net/p/tortoisesvn/code/trunk/` → `200` (HTML directory listing, `p/tortoisesvn/code - Revision 29844`); `https://svn.code.sf.net/p/keepassx/code/` → `200` (`Revision 387`). Meanwhile, `/p/<proj>/code/` for `dcplusplus` and `emule` → `404` (these projects do not use SF SVN).
- **Unverified**: Neither `svn` nor `cvs` clients are installed locally (`which svn cvs` only found `git`), so "pulling old revisions with an svn client" was not tested; anonymous CVS pserver access was also not tested.

### What Cannot Be Done

- No content search, no language/era filtering; the files section can only be crawled directory by directory per project.
- The API cannot be reliably called anonymously (Cloudflare challenges + UA dependency), making **unattended batch processing fragile**.
- If an old project only provides binaries or has missing attachments, no source code is available (DC++ is a fortunate exception).

---

## 10. Internet Archive

### What Can Be Done (Verified)

```bash
# CDX batch enumeration of historical URLs under a download directory (200, JSON)
curl -s "http://web.archive.org/cdx/search/cdx?url=downloads.sourceforge.net/project/dcplusplus/*&limit=10&output=json&collapse=urlkey&fl=original,timestamp,statuscode,mimetype,length"
# [["original","timestamp","statuscode","mimetype","length"],
#  ["http://downloads.sourceforge.net/project/dcplusplus/DC%20%20%200.801/DCPlusPlus-0.801.zip","20230306002443","301","text/plain","613"],
#  ["…/DCPlusPlus-0.781.exe","20230521120145","301","text/plain","611"], …]

# Fetch a page from a given year (302 to the nearest snapshot, with original response headers)
curl -sIL "http://web.archive.org/web/2005/http://dcplusplus.sourceforge.net/"
# 302 → 200; x-archive-orig-date: Sun, 01 Jan 2006 01:54:00 GMT; x-archive-orig-last-modified: Fri, 11 Nov 2005 17:01:28 GMT
```

- Metadata search API works: `https://archive.org/advancedsearch.php?q=sourceforge&fl[]=identifier&rows=3&output=json` → `200`, `numFound: 853`.
- Corpus check: `identifier:*sourceforge*` → `numFound=1298`, mostly shaped like `sourceforge.net-SUMMARIES-20220408-215204`; inspecting its metadata shows files such as `sourceforge.net-20140118082032-summary.tar.gz`—**these are crawl summaries (URL-level), not source code**. `identifier:googlecode*` → `numFound=0`.
- Full-text/scrape API `https://archive.org/services/search/v1/scrape?q=…`: `count=5` returns `400 {"error":"count '5' is too small (min count=100)"}`; `count=100&q=CDataStream` → `200`, with only 1 hit (`theses-and-dissertations`) → this is **metadata-level** matching, not "grepping inside code content".

### What Cannot Be Done

- CDX exhibited **more than 4 transient 503 errors** during this session (page title `Internet Archive: Temporarily Offline`, body "Internet Archive services are temporarily offline."); retrying the exact same command sometimes returned 200. Batch jobs must implement retries/backoff.
- No code content search; most source tarballs are not archived as objects, so "having a link in CDX" ≠ "the file can be fetched".
- The `timestamp` recorded by CDX is the crawl time and cannot be used as evidence of code era.

---

## 11. Other Backends and Public Datasets

| Target | Empirical Test | Conclusion |
|---|---|---|
| **Open Hub (Ohloh)** | `https://www.openhub.net/p/dcplusplus` → `403` (`Just a moment...`); `/api/v1/projects.json` → `403`; via `r.jina.ai` still 403 | Inaccessible from this machine; whether API v2 still provides service is **unverified** |
| **Freecode** | `http://freecode.com/` → 302 → `https://sourceforge.net/directory/development/development/` → `403` | Merged into the SourceForge directory; the original site no longer exists |
| **GH Archive** | `2026-12-01-0.json.gz` 200 (3.4 MB); `2011-02-12-0.json.gz` 200; `2011-02-11-0.json.gz` 404 | Free and anonymous, but **starts on 2011-02-12** and contains only event metadata (no file contents) → can only be used to locate "which repo/who committed when", not for stylometric matching |
| **BigQuery Public Datasets** | Documentation page `https://cloud.google.com/bigquery/public-data` 200, listing `github_nested` / `github_timeline` (from 2012 onward); the code snapshot dataset `github_repos` was not found on this page | Requires a GCP project; docs state "first 1 TB processed per project per month is free, billing must be enabled beyond that" → **has an account/billing barrier**, not anonymous |
| **SWH Full Dataset (annex)** | `https://annex.softwareheritage.org/public/dataset/` → `200` direct directory listing: `revisions-until-2018-02-13.txt.gz` **19G**, `graph/`, `origin-dump/`, `knownorigins/`, `files/`, `content-samples/`, `directory-ase-600-c-repos.tar` 2.3G, `license-blobs/`, `popular-contents/` … | **No authentication, directly pullable via HTTP**; this is the only realistic "full traversal" path, but at TB-scale volume it is infrastructure rather than a single query |
| **Alternatives to grep.app / searchcode / Sourcegraph** | See §3–§5 | At the content-search layer, Sourcegraph (anonymous) is the only remaining option usable from this machine that covers GitHub |

---

## 12. Engineering Assessment

### 12.1 "Reverse-Searching Authors in Pre-2008 C++ Code via Stylometry" — Which Pipelines Work and Which Break

**Verdict: No single backend supports "content search + upper date bound + language" simultaneously.** Empirical evidence item by item:

1. **GitHub Code Search**: Has content search and `language:`/`path:`, but **no date qualifiers at all**, and **the corpus itself has no pre-2008 repositories** (`created:<2008-01-01` yields 1 repo site-wide, 0 in C++). Thus GitHub can only search "copies moved onto GitHub after 2008", and cannot server-side truncate the scope to pre-2008.
2. **Sourcegraph Public Instance**: Has content search, regex, and `lang:`/`file:`, and works anonymously; however, `repo:has.commit.before(...)` **empirically always returns empty** (failing to match even indexed wxWidgets), meaning **upper-bound date filtering is unusable**. Its corpus also covers only GitHub.
3. **Debian codesearch**: Has content search + regex + `filetype:c++`/`package:`/`path:`, and works anonymously; however, it **only has sid** (current unstable), which is essentially "Debian sources still alive today".
4. **searchcode.com**: The global index no longer exists (legacy endpoint returns 404), and the new service searches only one repository at a time.
5. **grep.app**: Outbound requests from this machine are 100% blocked by Vercel challenges (including robots.txt), preventing automation; the index skews toward high-star GitHub repositories (empirically wxWidgets/aMule/audacity are present, while small DC++ mirrors are absent).
6. **Software Heritage**: Broadest coverage, preserves CVS commit dates (empirically verified 2003-06-15), and supports archive downloads, but **has no content-search endpoint** (`content/search` returns 404; official catalog search only offers URL and metadata lookup) → only "enumerate + download + local grep" is possible.
7. **Google Code / SourceForge / snapshot.debian.org**: Can retrieve original old source code (all three verified working), but none have **content search or era filtering**, nor **an anonymously enumerable full manifest** (Google Code bucket listing returns 401; SF directories can only be crawled; snapshot must be queried by package name).

In other words: **Today, the "stylometric fingerprinting" step can only operate on "old projects that have been migrated to GitHub"; whereas the bulk of "pre-2008 + Windows C++ + CVS/SVN era" code must follow an offline pipeline of "enumerate origins first, then batch download, then local grep".**

### 12.2 Feasible Backend Combinations (in Recommended Order)

**Combination A (Hours-scale, for verification / fast hits)**

1. Anonymous Sourcegraph + `patterntype:regexp` for initial screening of stylistic snippets (4-space indentation, Allman, `if (x)` vs `if(x)`, `return (x)`, `//` comment density, `f`-prefixed booleans, etc.), adding `archived:yes fork:yes` so archived repositories are not missed;
2. GitHub code search (requires token) for cross-validation, refining with `language:cpp path:`;
3. Debian codesearch with `filetype:c++ package:REGEXP` for stylistic snippet comparison against "veteran C++ packages" (it covers packages that already existed before 2008, such as wxwidgets-family packages and various P2P clients—except the contents are current versions).

**Combination B (Days-to-weeks-scale, for genuine pre-2008 coverage)**

1. SWH `origin/search/<url regex>` to enumerate target hosting domains: `^rsync://a\.cvs\.sourceforge\.net/`, `^https?://code\.google\.com/p/`, `gna.org`, `berlios.de`, `alioth.debian.org`;
2. For each origin: `visit/latest` → `snapshot` → `revision` (extract `date`, `type`; CVS also includes dates) → fetch packages with history via `/api/1/vault/gitfast/`, or fetch a single-revision tree via `/api/1/vault/flat/swh:1:dir:<dir>/` (empirically tested: POST returns `status: done` immediately, and a 37 KB bundle downloads in 2.22 s);
3. Store locally and build a text index (one of ripgrep + custom trigram / zoekt / self-hosted DCS) before running stylistic statistics;
4. For what SWH lacks (Google Code private attachments, SF file area binaries/archives), supplement with the SourceForge file area + Google Code `source-archive.zip`.

**Combination C (Weeks-scale, only when full coverage is needed)**: Directly ingest datasets from `annex.softwareheritage.org` (`revisions-until-2018-02-13.txt.gz` measured at 19 GB, plus `graph/`, `origin-dump/`), or self-host Debian Code Search (FAQ: ~1 USD/hour, 16 vCPU/64 GB, ~1 hour import) to handle batch load instead of hitting public instances.

### 12.3 Bottlenecks (Where You Will Get Stuck)

| Bottleneck | Empirical Evidence | Consequence |
|---|---|---|
| No combined "content + era" query | GitHub has no date qualifier; Sourcegraph `has.commit.before` is always empty; DCS only has sid | Must batch-download first and filter locally → cost jumps from "a few API calls" to "TB-scale engineering" |
| SWH rate limit of 10 requests/minute | 429 immediately after the 10th request within the same minute, `X-Ratelimit-Limit: 10`, `Expected available in 48 seconds` | Estimated at 4–6 API calls per origin, ~100–150 origins/hour → can only cover a "target subset", not the entire web |
| SWH has no full-text search | `/api/1/content/search/` → 404; the API directory only has `origin/search` (URL) and `origin/metadata-search` (metadata) | The "search first, download later" pattern does not work; only "download first, search later" is viable |
| Anti-scraping walls | Direct connection to grep.app returns 429 (Vercel challenge, including robots.txt); SourceForge REST returns 403 (`cf-mitigated: challenge`); Open Hub returns 403 | Automation against these three backends relies entirely on "luck / a browser" and cannot serve as a production dependency |
| No full-inventory listing | Google Code bucket list returns 401 + `downloads.json` returns 403; `/archive/search` returns only an HTML shell | For Google Code, one can only "gamble one by one on known project names" |
| IA availability jitter | 4+ instances of 503 "Temporarily Offline" during this test | Batch CDX queries must use retries/backoff |
| Archives contain only final state | Google Code `source-archive.zip` was empirically found to contain only a `.svn` working copy (no history); SWH SF CVS has 3 visits (starting from 2023), while revision dates go back to 2003 | Era determination must rely on SWH revision `date` or internal file clues; Google Code final-state bundles themselves carry no temporal evidence |

### 12.4 Required Credentials (Explicit Checklist)

| Credential | Used For | Required Here? | Notes |
|---|---|---|---|
| GitHub PAT (classic or fine-grained, with public repo read permission for code search) | `GET /search/code` | Required, but not obtained this time (task rules forbid looking for tokens) | Docs: this endpoint "requires you to authenticate", limited to 10 req/min; unauthenticated search cap is 10 req/min, authenticated is 30 req/min (except code search) |
| GitHub account login session | Web code search (supports `/regex/`) | Required | Anonymous requests return `logged_in:false`, `result_count:0` |
| Debian Code Search API key (`x-dcs-apikey`) | Switches quota from "shared anonymous" to your own | Optional | `https://codesearch.debian.net/apikeys/`; FAQ explicitly states batch loads are rate-limited and recommends self-hosting |
| Google Cloud project (+ billing) | BigQuery public datasets (GH timeline / possible GitHub code snapshot datasets) | Required | First 1 TB/month free |
| None | Sourcegraph anonymous stream/GraphQL, SWH API, SWH annex datasets, SourceForge downloads, Google Code bucket objects, snapshot.debian.org, IA/Wayback CDX, GH Archive, Debian codesearch `/grep` and `/api/v1/search` | All empirically verified usable anonymously | SWH has no key mechanism, only a hard rate limit of 10 req/min |
| Browser / JS execution environment (not a token) | grep.app, Open Hub, SourceForge REST | Effectively required | curl could not pass challenges in this test; the `r.jina.ai` proxy also worked for only 1 request |

### 12.5 Effort Scale (Estimates Based on Measured Throughput)

| Task | Scale | Basis |
|---|---|---|
| Initial stylistic-snippet screening with anonymous Sourcegraph + cross-checking with GitHub code search (dozens of queries) | **Hours-scale** (1–4 h) | Anonymous stream queries return in sub-second to a few seconds; `type:repo . count:5000` took 2.8 s; 5 consecutive queries all returned 200 |
| Targeted sample verification immediately available (a few SF project source bundles + a few Google Code final-state bundles + old source packages from snapshot) | **Hours-scale** (1–3 h) | DC++ 2001 zip 76 KB in one GET; agenda 116 KB in one GET; wxwidgets2.6 2006 source available via 302 |
| Building a local corpus of "SourceForge CVS-era candidates" and running local grep (target subset, not web-wide) | **Days-scale** (several days) | SWH 10 req/min × 4–6 calls each → ~100–150 origins/hour; plus writing a gitfast/flat fetch, unpacking, and text-indexing pipeline |
| Covering all pre-2008 candidates (SWH full dataset + self-hosted index) | **Weeks-scale** (several weeks) | Single annex file `revisions-until-2018-02-13.txt.gz` is 19 GB; total origins 467,992,727; self-hosted DCS requires ~1 h import + 1 USD/h machine |

> Note that the "hours-scale" estimates cover only retrieval and downloading of **known candidates**; the bottleneck for "reverse-lookup of an unknown author" lies in the first row of §12.3—without combined content+era queries, there is no way to "scan the entire pre-2008 C++ corpus in a single query".

### 12.6 Clearly Infeasible Parts

1. **Infeasible: Content / full-text search on Software Heritage** — The endpoint does not exist (`content/search` returns 404; the official directory confirms search only covers URLs and metadata).
2. **Infeasible: Server-side "content + date upper-bound" filtering on any backend** — GitHub has no date qualifier; Sourcegraph `repo:has.commit.before(...)` empirically always returns empty; Debian codesearch only has sid; SWH has no content search.
3. **Infeasible: Using grep.app as an automated backend** — Local egress receives 100% 429 (Vercel challenge, blocking even `robots.txt`; changing UA/HTTP1.1 does not help; proxy also succeeded only once).
4. **Infeasible: Using searchcode for global code search** — Old API returns 404; new API explicitly states "one repository per request / no cross-repository or global search".
5. **Infeasible: Finding C++ repositories "born before 2008" on GitHub** — Quantitative fact: `created:<2008-01-01` has 1 repo site-wide (Ruby), and 0 in C++.
6. **Infeasible: Anonymously enumerating all Google Code projects or historical attachments** — Bucket list returns 401, `downloads*.json` returns 403, and `/archive/search` returns only an HTML shell.
7. **Infeasible (today): Open Hub API and Freecode** — The former returns 403 Cloudflare challenge (unreachable from both local host and proxy; API status unverified); the latter 302s into the SourceForge directory and then returns 403.
8. **Infeasible: Using GH Archive to cover 2008** — Data starts at 2011-02-12 (2011-02-11 empirically returns 404).

### 12.7 One-Sentence Summary (For Decision-Makers)

- **What can be done immediately**: Sourcegraph (anonymous, regex-capable, filterable by `lang:`/`file:`, though covering only GitHub with no upper date bound) + Debian codesearch (`filetype:c++` + `package:`/`path:`, covering only current sid) + targeted retrieval from SourceForge/snapshot/Google Code are all **on the order of hours**.
- **To capture the "pre-2008" dimension, the only option is Software Heritage's "URL enumeration + dated revision + gitfast/flat packaging," at the cost of 10 requests/minute and a TB-scale local corpus, making it a days-to-weeks engineering effort**.
- **There is no "single-API query-all" solution**; any claim of being able to exhaustively search by pre-2008 + C++ + style in one pass directly conflicts with the 6 hard facts established in our empirical tests (§12.6).
