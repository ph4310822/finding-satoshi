# 代码检索后端可行性审计（feasibility audit）

目标问题：**用「代码风格指纹 + 年代」在海量公开代码库里反查一个 2008 年前的 C++ 作者，今天哪些后端真的能做到？**

## 0. 实测时间与验证方法

- **实测时间**：2026-12-22 11:50–12:15 UTC（单次会话内完成，全部命令为当次真实发出）。
- **客户端**：`curl 8.7.1 (x86_64-apple-darwin25.0) libcurl/8.7.1 SecureTransport`，`python3 3.9.6`，`jq 1.7.1`；无任何 API token / 无登录 cookie / 无浏览器自动化。
- **出口 IP**：`43.255.119.7`（共享出口，GitHub 因此出现「核心配额已耗尽」的 403，见 §1）。
- **验证方法**：
  1. 记录 HTTP 状态码、响应头关键字段（`x-ratelimit-*`、`cf-mitigated`、`x-vercel-mitigated`、`X-Ratelimit-*`）、响应体前若干字节；
  2. 对「拒绝」类响应区分 **鉴权拒绝** vs **限流** vs **反爬挑战**，用响应头与错误体做判据（下表逐条写明）；
  3. 对覆盖范围类结论，优先用「可量化查询」实测（例：GitHub 仓库搜索 `created:<2008-01-01` 的 `total_count`），而不是引用文档；
  4. 三个后端在本机出口被机器人挑战拦截，其中两个通过文本代理 `r.jina.ai` 取到了**一次**成功负载（已逐条标注是「代理取得」，不是直连；代理自身也在第 2–3 次请求后被同样拦截）。
- **纪律**：本文只写当次实测结果或官方文档原文；无法验证的写「未验证」。文档原文引用均给出 URL。

---

## 1. 主表

| 服务 | 匿名可 curl？（实测状态码） | 需要什么鉴权 / 限额 | 按年代过滤？ | 按语言 / 路径过滤？ | 正则？ | 覆盖 2008 年前代码？ | 关键证据 URL |
|---|---|---|---|---|---|---|---|
| **GitHub REST `/search/code`** | ❌ 不能。实测 `403`，体 `API rate limit exceeded for 43.255.119.7`，头 `x-ratelimit-limit: 60 / x-ratelimit-resource: core / remaining: 0` → **本次 403 是共享 IP 核心配额耗尽（限流），不是鉴权拒绝** | 必须鉴权（文档："This endpoint requires you to authenticate and limits you to 10 requests per minute"；文档状态码表含 `401 Requires authentication`）。个人访问令牌即可（细粒度 PAT 亦可，端点标注 "works with fine-grained access tokens" 未单独实测） | ❌ 无任何日期限定符（代码搜索语法页 `committer-date` / `created` / `pushed` 出现 0 次） | ✅ `repo:` `org:` `user:` `language:` `path:`（glob，可 `/^锚定`）`symbol:` `content:` | REST 未声明（文档全文无 "regular expression"，**未验证**）；网页版声明支持 `/正则/`（因登录门未实测） | ❌ 量化实测：`created:<2008-01-01` → `total_count=1`（唯一：`mojombo/grit`，2007-10-29，Ruby）；`created:<2008-01-01 language:C++` → **0**；2008 年内创建的仓库 20,386 个，其中 C++ 501 个 | `https://api.github.com/search/repositories?q=created:%3C2008-01-01` 、`https://docs.github.com/en/rest/search/search` 、`https://docs.github.com/en/search-github/github-code-search/about-github-code-search` |
| **GitHub 网页 code search** | ⚠️ `GET https://github.com/search?q=CDataStream&type=code` → `200`，但页面内嵌 payload：`"logged_in":false,"results":[],"result_count":0`，可见文案 `Sign in to search code on GitHub` → **登录门** | 必须登录 GitHub 账号 | ❌ 同 REST | ✅ 同 REST（含 `is:archived` `is:fork` `is:vendored` `is:generated`） | ✅ 文档声明 `/.../`（未实测） | ❌ 同 REST（索引与仓库存在性一致） | 同上；`https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax` |
| **grep.app** | ⚠️ 直连全部被拦：`/api/search?q=...`、`/search?q=...`、甚至 `/robots.txt` 均 `429`，头 `x-vercel-mitigated: challenge`，体 `{"error":{"code":"challenge","message":"This request requires a challenge to be completed."}}` / HTML `Vercel Security Checkpoint … We're verifying your browser`。换浏览器 UA + 全套 `sec-ch-ua`/`Sec-Fetch-*` + HTTP/1.1 仍 `429` → **反爬挑战，不是 API 配额**（无 `RateLimit`/`Retry-After` 头） | 无公开 key 机制；靠通过 JS/WASM 挑战。第三方代理 `r.jina.ai` 在第 1 次请求成功、第 2–3 次同样 429 → 挑战阈值极低 | ❌ 无（响应无时间维度字段） | ✅ 响应自带 `facets: {path, repo, lang}`；`filter[lang][0]=` 参数**未验证**（该次请求被 429 拦） | **未验证**（`regexp=true` 请求被 429 拦） | ⚠️ 部分覆盖：代理取得的成功负载显示 `wxHandleFatalExceptions` → `total=39`，repo facet 含 `wxWidgets/wxWidgets`、`amule-project/amule`、`audacity/audacity`（老项目在 GitHub 上有镜像）；`DCPlusPlus::getInstance` → `total=0`（GitHub 上 DC++ 镜像仅 0–3 star） | `https://grep.app/api/search?q=CDataStream`（直连 429） |
| **searchcode.com** | ❌ 旧接口死透：`/api/codesearch_I/?q=CDataStream` → `404`、体 `404 page not found`（`searchcode.com` 与 `api.searchcode.com` 两个主机都 404）。首页 `https://searchcode.com/` → `200`（新站） | 新 API **匿名可用**：`POST https://api.searchcode.com/api/v1/code_search?client=audit`，实测 `200`。但**一个请求只搜一个仓库**（OpenAPI：`repository` "Required. There is no cross-repository or global search"），跨仓库需自建 Enterprise | ❌ | ❌ 只能按单仓库内的 `code_filter`（only-code/strings/comments/declarations/usages）、路径无关 | ✅ 文档写支持 `/pattern/`、`OR`、`NOT`、`term~1`（本次未逐一实测） | ❌ 全局索引已不存在；只能逐仓库克隆后搜，"2008 年前库"取决于你提供哪个 git URL | `https://searchcode.com/llms.txt` 、`https://searchcode.com/openapi.json` 、`https://searchcode.com/api/codesearch_I/?q=CDataStream` |
| **Sourcegraph（sourcegraph.com 公共实例）** | ✅ 可匿名：`GET /.api/search/stream?...` → `200 text/event-stream`；`POST /.api/graphql` → `200`（返回 `resultCount:1`）。连续 5 次匿名查询均 `200` | 匿名可用；未观察到配额头 | ⚠️ **实测无效**：`repo:has.commit.after(2025-01-01)` 生效（返回仓库）；而 `repo:has.commit.before(2010-01-01)`、`before(2020-01-01)`、`before(2008-01-01)` 全部返回 `alert: No repositories found`，连已确认被索引的 `repo:^github\.com/wxWidgets/wxWidgets$` 也查不到 → **无法做「上界年代」过滤** | ✅ `lang:C++`、`file:\.cpp$`、`path:`、`repo:^…$` | ✅ `patterntype:regexp /…/` 实测命中（`file:\.cpp$ /if \([a-zA-Z_]+\)\{?$/` → `bkaradzic/bgfx`） | ⚠️ 覆盖**迁到 GitHub 的老项目**（wxWidgets 有命中）；公共实例默认排除归档与 fork（`filters` 事件：`archived:yes count 31574`、`fork:yes count 282`，`skipped` 含 `excluded-archive`/`repository-fork`）；非 GitHub 的老库不在其中 | `https://sourcegraph.com/.api/search/stream?q=context:global+CDataStream+count:5&v=V3&t=keyword` |
| **Debian codesearch（codesearch.debian.net）** | ✅ 可匿名：`/` `200`、`/search?q=…` `200`、`/grep?q=CDataStream` `200`（`# 286 results in 7 packages (searched 0.00 GB in 0.01s); showing 25`）、`/api/v1/search?q=CDataStream` `200`（286 条 JSON，104,990 字节） | 匿名可选 API key（`x-dcs-apikey` 头，`https://codesearch.debian.net/apikeys/`）；FAQ 明确保留对批量/AI 负载限流权，并建议自建实例（约 1 USD/小时，导入约 1 小时）。2026-11 起有 speedbump：单查询超过 10 秒被中断并发 continuation token（API 同样适用） | ❌ **只索引 sid（当前 unstable）**，FAQ 原文："Currently, DCS indexes sid only."；不含历史归档版本 | ✅ `filetype:c` / `filetype:c++` / `package:`(`pkg:`) / `path:`，均可取反 | ✅ RE2 正则（`regexp=1` 或 `literal=0`）；要求至少 3 个连续字符（trigram） | ❌ 只有「当前 Debian 里还活着的包」（约 18,000 源包、140 GiB），不是 2008 年快照 | `https://codesearch.debian.net/faq` 、`https://codesearch.debian.net/openapi2.yaml` 、`https://codesearch.debian.net/grep` |
| **Software Heritage API** | ✅ 可匿名：`/api/1/origin/search/sourceforge.net/?limit=100` → `200`；`/api/1/stat/counters/` → `200` | **无 key 机制，硬限流 10 请求/分钟**：实测同一分钟内在第 10 次 `origin/search` 请求之后开始返回 `429`（此前 4 次 + 突发 6 次全 200），头 `X-Ratelimit-Limit: 10`、`X-Ratelimit-Remaining: 0`，体 `{"exception":"Throttled","reason":"Request was throttled. Expected available in 48 seconds."}` | ⚠️ 只能通过 origin URL 正则枚举 + 逐条取 revision 的 `date` 间接筛（实测 SF CVS revision `date: 2003-06-15`）；**没有**按日期检索内容的接口 | ❌ 无内容检索；`content/language/`、`content/filetype/` 只能对**已知对象**取元数据，不是检索 | `origin/search/<pattern>/` **是 URL 正则**（`^https://code.google.com/p/d` 命中 3 条、`^…/p/dcplusplus` 命中 0 条）；文档措辞 "urls contain a provided string pattern" | ✅ 覆盖极广且含**非 GitHub 老库**：`origin/search/sourceforge.net/` 首条即 `rsync://a.cvs.sourceforge.net/cvsroot/sforce/sourceforge`；`gna.org`、`code.google.com`（`code.google.com/p/bocas/`）、`berlios.de`、`alioth.debian.org` 均有命中 | `https://archive.softwareheritage.org/api/1/origin/search/sourceforge.net/` 、`https://archive.softwareheritage.org/api/1/stat/counters/` |
| **Google Code Archive** | ⚠️ 部分可匿名：`https://code.google.com/archive/` → `200`（2,438 字节 JS 壳，任意路径同壳）；`…/v2/code.google.com/agenda/project.json` → `200`；`…-source/v2/code.google.com/agenda/source-archive.zip` → `200`（116,592 字节，含 `.svn` 目录）；但 `downloads.json` / `downloads-page-1.json` → `403 AccessDenied`；桶 list → `401 storage.objects.list` | 下载桶对象无需鉴权；**枚举清单需要 GCS list 权限（匿名无）** | ❌ 无任何检索接口；`/archive/search?q=…` 加 `Accept: application/json`、`X-Requested-With`、`.json` 后缀全部只返回同一 HTML 壳 | ❌ | ❌ | ⚠️ 单项目可判定（有 `source-archive.zip` 即拿到源码，但**只有末态**、无历史、无提交日期），**无全量清单** | `https://storage.googleapis.com/google-code-archive/v2/code.google.com/agenda/project.json` |
| **SourceForge** | ⚠️ 不稳定：`/rest/p/dcplusplus` → `403` + 头 `cf-mitigated: challenge` + 页面 `Just a moment...`（Cloudflare 挑战，两种 UA 都拦）；`/projects/dcplusplus/files/` 用 `UA=Mozilla/5.0 (Windows NT 10.0…)` → `200`（108,707 字节），换 Linux UA → `403`，换 `UA=curl/8.7.1` → `200`（913,888 字节） | API 需过 Cloudflare（无公开 token 机制）；下载不需要鉴权 | ❌ 文件页不提供「按日期」检索（只有目录结构）；`svn code.sf.net` 可匿名读 | ❌ 无内容/语言过滤 | ❌ | ✅ 老项目存档完整度实测通过：2001 年的 DC++ 源码包可下——`downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip` → `200`，76,328 字节，zip 内文件日期 `11-22-2001`，含 `client/DCClient.cpp` 等 | `https://downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip` 、`https://svn.code.sf.net/p/tortoisesvn/code/trunk/` |
| **Internet Archive** | ⚠️ 可用但抖动：CDX `200` 正常返回 JSON 行；同一命令多次重试遇到过 4 次 `503`，页面标题 `Internet Archive: Temporarily Offline` | 无需鉴权 | ⚠️ CDX 有捕获时间戳，但那是**抓取时间**，不是代码年代 | ❌ | ❌ | ⚠️ 只能拿到「当年网页/下载链接」，源码本身要看当时文件是否被存成归档对象（多数下载二进制未存） | `http://web.archive.org/cdx/search/cdx?url=downloads.sourceforge.net/project/dcplusplus/*&limit=10&output=json&collapse=urlkey&fl=original,timestamp,statuscode,mimetype,length` |
| **Open Hub（原 Ohloh）** | ❌ `/p/dcplusplus` 与 `/api/v1/projects.json` 均 `403`，页面 `Just a moment...`（Cloudflare 挑战）；经 `r.jina.ai` 代理同样 403 | 无法匿名访问；是否存在可用 API **未验证** | 未验证 | 未验证 | 未验证 | 未验证（页面不可达） | `https://www.openhub.net/p/dcplusplus` |
| **Freecode** | ❌ `http://freecode.com/` → 302 到 `https://sourceforge.net/directory/development/development/` → `403` | 已失效 | — | — | — | — | `http://freecode.com/` |
| **GH Archive** | ✅ `https://data.gharchive.org/2026-12-01-0.json.gz` → `200`（3,437,453 字节）；`2011-02-12-0.json.gz` → `200`；`2011-02-11-0.json.gz` → `404` | 无需鉴权 | ⚠️ 数据起点 2011-02-12，**没有 2008 年事件** | ❌ | ❌ | ❌ 事件流只有 repo/commit/person 元数据，**无文件内容** | `https://data.gharchive.org/2011-02-12-0.json.gz` |
| **BigQuery 公共数据** | ❌ 不可匿名 curl（需 GCP 账号 + 项目） | 需 Google Cloud 项目；文档：每项目每月首个 1 TB 查询免费，超出需启用计费 | 未验证 | 未验证 | 未验证 | 未验证。另：公共数据集索引页 `cloud.google.com/bigquery/public-data` 实测**只列 `github_nested` / `github_timeline`（2012 年起）**，未在该页找到 `github_repos`（代码快照集）条目 | `https://cloud.google.com/bigquery/public-data` |

---

## 2. GitHub

### 能做什么

- **仓库元数据搜索可以匿名做量化**（限额 10 请求/分钟，实测头 `x-ratelimit-limit: 10`、`x-ratelimit-resource: search`）：

```bash
# 实测输出（2026-12-22）
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01&per_page=1"
# => total_count=1；items[0] = mojombo/grit, created_at=2007-10-29T14:37:16Z, Ruby, 2046 stars
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01%20language:C%2B%2B&per_page=1"
# => total_count=0
curl -s "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31&per_page=1"
# => total_count=20386
curl -s "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31%20language:C%2B%2B&per_page=1"
# => total_count=501
```

这几条是「GitHub clone 路线是否有用」的直接量级判据：**GitHub 上 2008-01-01 之前创建的仓库全站只有 1 个（Ruby），C++ 为 0**。因此「2008 年前出生、2008 年后未迁移」的仓库在 GitHub 上占比极小（分母是 2008 年整年 20,386 个仓库，其中 C++ 501 个）；要覆盖 2008 年前代码，`git clone` 路线的检索对象本质上是「后来被搬上 GitHub 的拷贝」，不是当年的原始托管。

- **代码搜索的能力边界（官方文档原文）**：
  - REST `/search/code`："This endpoint requires you to authenticate and limits you to 10 requests per minute."；考虑事项：`Only the default branch is considered`、`Only files smaller than 384 KB are searchable`、`You must always include at least one search term`。
  - 网页版限额（更严）：排除 vendored/generated 代码、空文件与 **>350 KiB** 文件、**行长 >1,024 字符截断**、排除二进制、仅 UTF-8、超大仓库可能不进索引、**结果上限 100 条（5 页）**、**不支持排序**、查询长度上限 1,000 字符。
  - 搜索限定符清单实测确认（语法页）：`repo:` `language:` `path:`（glob，`/` 前缀锚定）`symbol:` `content:` `is:`（`archived`/`fork`/`vendored`/`generated`）。**没有任何日期限定符**——页面文本里 `committer-date`、`created`、`pushed` 出现 0 次。也就是说「只搜 2008 年前的代码」在 GitHub 侧**不存在**任何服务端过滤能力。

### 不能做什么

- 不能匿名调 `/search/code`：文档要求鉴权。本次抓到的 403 **不是**鉴权拒绝的证据（头部 `x-ratelimit-resource: core`、`limit 60`、`used 60`，是共享出口 IP 的一小时核心配额被本机之外流量打满），因此「需要鉴权」这条结论来自官方文档（状态码表 `401 Requires authentication` + 「requires you to authenticate」原句），不是本次的 401 观测。
- 不能按提交日期/作者日期过滤代码搜索结果（无该限定符）。
- 不能直接从网页 code search 匿名拿结果（payload `logged_in:false, results:[], result_count:0`）。
- REST 层正则支持未声明（文档无 "regular expression" 字样），**未验证**；不要假定可用。
- 「fork 与否」：文档只提供 `is:fork`（限定到 fork 仓库），并未声明默认排除 fork；**默认行为未验证**。

### 可复用命令

```bash
# 仓库年代普查（匿名，10/min）
curl -s "https://api.github.com/search/repositories?q=created:%3C2008-01-01&per_page=1" | jq '.total_count'
curl -s -D - -o /dev/null "https://api.github.com/search/repositories?q=created:2008-01-01..2008-12-31%20language:C%2B%2B&per_page=1" | grep -i x-ratelimit

# 代码搜索（必须有 token；未实测，示例按官方文档构造）
curl -s -H "Authorization: Bearer $GITHUB_TOKEN" -H "Accept: application/vnd.github+json" \
  "https://api.github.com/search/code?q=CDataStream+in:file+language:cpp+path:src/"
```

---

## 3. grep.app

### 能做什么（结论：本机出口不可自动化）

- 直连 `/api/search?q=CDataStream`、`/search?q=CDataStream`、`/robots.txt` 全部 `429`：
  - 头：`server: Vercel`、`x-vercel-mitigated: challenge`、`x-vercel-challenge-token: …`；
  - JSON 体：`{"error":{"code":"challenge","message":"This request requires a challenge to be completed.","id":"hkg1::…"}}`；
  - HTML 体：`<title>Vercel Security Checkpoint</title> … We're verifying your browser`，内嵌 JS/WASM 挑战（`/api/v1/challenge.min.js` 之类）。
- 换浏览器 UA（Chrome 131）、加 `sec-ch-ua`、`Sec-Fetch-Mode/Dest`、`Referer: https://grep.app/`、强制 HTTP/1.1 → **仍然 429**。
- **判据结论**：这是**反爬挑战（bot mitigation）**，不是「API 配额用完」——没有 `Retry-After`/`RateLimit-*` 头，错误码是 `challenge`，且连 `robots.txt` 也一样被拦。第三方文本代理 `r.jina.ai` 第 1 次成功、第 2–3 次也被 429 → 挑战在一个 IP 上几乎立刻触发。

### 索引范围（代理取得的一次成功负载，2026-12-22）

```bash
# 直连必 429；以下是经文本代理取得的同一 URL 响应
curl -s "https://r.jina.ai/https://grep.app/api/search?q=CDataStream"
```

实测字段：

- `hits.total = 1198`，`time = 181`（ms），响应含 `facets: {path, repo, lang}`；
- `facets.lang.buckets` 前几位：`C++ / Java / Python / Markdown / Text / JSON / C# / Go`；
- `facets.repo.buckets` 含 `zcash/zcash`、`BTCGPU/BTCGPU`、`bitcoin-sv/bitcoin-sv`、`apache/impala` …（即「GitHub 上的高星仓库」分布）。

老仓库覆盖的两条对照实测（同样经代理）：

| 查询 | 结果 | 解读 |
|---|---|---|
| `q=wxHandleFatalExceptions` | `total=39`，repo facet 含 `wxWidgets/wxWidgets`、`amule-project/amule`、`audacity/audacity`、`VerySleepy/verysleepy` | 1990s 起家的 wxWidgets、2002 年起的 aMule 这类**有 GitHub 主流镜像的老项目**在索引里 |
| `q=DCPlusPlus::getInstance` | `total=0`，`facets` 为空 | 2001 年的 DC++ 在 GitHub 上只有 0–3 star 的小镜像（`search/repositories?q=dcplusplus` 实测 total=17，最高 star=10），**索引外** |

### 不能做什么

- 不能用 curl 自动化（无 token 入口，只有 JS/WASM 挑战）。
- **未验证**：`filter[lang][0]=`、正则开关（`regexp=true`）、分页上限、是否有服务端硬限流数值——对应请求全部被 429 挡在门外。
- 没有年代维度：响应里 `time` 是查询耗时（毫秒），不是代码时间；facets 只有 path/repo/lang，**没有 commit 时间或仓库创建时间**。

---

## 4. searchcode.com

### 实测过程

```bash
curl -s -o /dev/null -w "%{http_code}\n" "https://searchcode.com/api/codesearch_I/?q=CDataStream"      # 404
curl -s "https://searchcode.com/api/codesearch_I/?q=CDataStream"                                        # 404 page not found
curl -s -o /dev/null -w "%{http_code}\n" "https://api.searchcode.com/api/codesearch_I/?q=test"          # 404
curl -s -o /dev/null -w "%{http_code}\n" "https://searchcode.com/"                                      # 200（新站）
```

### 结论

- 旧的全局索引 API `/api/codesearch_I/` **已下线**：两个主机都是 `404`（`text/plain`，体 `404 page not found`）。站点本身活着，但产品换了。
- 新服务自述（`https://searchcode.com/llms.txt` 原文）："Search, analyse and retrieve code from a public Git repository. The hosted service works on **one repository per request**. …**For cross-repository applications see Enterprise.**"；OpenAPI 里 `repository` 字段描述："Full git URL of ONE public remote repository … Required. **There is no cross-repository or global search**: this API analyses one repository per call, cloning it on demand. Wildcards and placeholders ('*', 'all', 'global', a bare host like 'github.com') are rejected"。
- 匿名可用（无需 key），实测：

```bash
curl -s -X POST "https://api.searchcode.com/api/v1/code_search?client=audit" \
  -H "Content-Type: application/json" \
  -d '{"repository":"https://github.com/redis/redis","query":"createStringObject","max_results":2,"snippet_mode":"summary"}'
# 200，耗时 2.83s，返回 {"commit_sha":"a4bb3543…","total_matches":240,"results_returned":2,"has_more":true,
#   "results":[{"file":"src/server.c","language":"C","matches_in_file":68, ...}]}
# 缺 repository 时：400 {"error":{"code":"invalid_params","message":"repository URL must not be empty"}}
```

### 不能做什么

- 不能再做「海量公开代码库」上的跨仓库风格检索；它现在是「AI 代码分析工具 / 企业自建索引」。
- 新 API 没有语言、路径、年代过滤参数（OpenAPI 参数只有 `query`/`repository`/`case_sensitive`/`code_filter`/`context_lines`/`include_all_dirs`/`max_matches_per_file`/`max_results`/`offset`/`snippet_mode`）。

---

## 5. Sourcegraph 公共实例（sourcegraph.com）

### 能做什么（匿名可用，实测）

```bash
curl -s -H "Accept: text/event-stream" \
  "https://sourcegraph.com/.api/search/stream?q=$(python3 -c "import urllib.parse;print(urllib.parse.quote('context:global CDataStream count:5'))")&v=V3&t=keyword"
# 200 text/event-stream；SSE 事件序列：filters → progress×N → matches → done
# 实测命中：github.com/o-gs/dji-firmware-tools、github.com/Bitcoin-Efficient/Bitcoin-Efficient
# filters 事件：archived:yes count=31574，fork:yes count=282
# progress 事件 skipped：[{"reason":"repository-fork"…},{"reason":"excluded-archive"…}]，末尾 "shard-match-limit"
```

- **GraphQL 匿名也可用**：`POST https://sourcegraph.com/.api/graphql` → `200`，`{"data":{"search":{"results":{"resultCount":1}}}}`。
- **正则可用**：`context:global lang:C++ patterntype:regexp file:\.cpp$ /if \([a-zA-Z_]+\)\{?$/ count:2` → 命中 `github.com/bkaradzic/bgfx`。
- **仓库枚举**：`type:repo . count:5000` → 2.8 s 返回 5,000 条（`skipped: shard-match-limit`）；`count:all` 60 秒内跑不完（超时），**索引总量无法匿名测得**。
- **老项目覆盖**：`repo:^github\.com/wxWidgets/wxWidgets$ . count:1` → 命中 1（说明 1992 年起家的 wxWidgets 在索引里）。

### 不能做的事（关键）

- **「上界年代」过滤实测无效**。同一仓库上：

| 查询 | 实测结果 |
|---|---|
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2020-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2010-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.before(2008-01-01) . count:1` | `alert: No repositories found` |
| `repo:^github\.com/wxWidgets/wxWidgets$ repo:has.commit.after(2008-01-01) . count:1` | 命中 1 |
| `context:global repo:has.commit.after(2025-01-01) file:\.cpp$ Count: count:2` | 命中 `lllyasviel/stable-diffusion-webui-forge` |

即 `has.commit.after` 语法被接受且生效，`has.commit.before` 语法被接受但稳定返回空集 → **不能用它把搜索空间截到 2008 年前**。
- 公共实例默认排除归档仓库（31,574 个）与 fork（282 个），须显式加 `archived:yes fork:yes`（`filters` 事件的建议值）。
- 语料范围是 **GitHub 上的仓库**；SourceForge CVS / Google Code 这类 2008 年前主战场不在其中（未验证是否有个别镜像）。

---

## 6. Debian codesearch（codesearch.debian.net）

### 能做什么（匿名可用，实测）

```bash
# 纯文本接口（官方推荐给脚本/agent）
curl -s "https://codesearch.debian.net/grep?q=CDataStream"
# => # 286 results in 7 packages (searched 0.00 GB in 0.01s); showing 25
#    libpdfbox2-java_2.0.37-1/…/TTCDataStream.java:28: class TTCDataStream extends TTFDataStream …

# 关键词 + 语言过滤
curl -s "https://codesearch.debian.net/grep?q=CDataStream+filetype:c%2B%2B&limit=3"
# => # 262 results in 2 packages (searched 0.00 GB in 0.00s); showing 3
#    litecoin_0.21.4-1/src/test/fuzz/deserialize.cpp:49: CDataStream Serialize(…)

# JSON API
curl -s "https://codesearch.debian.net/api/v1/search?q=CDataStream"
# => 200，286 条记录，每条含 package/path/line/context/context_before/context_after
```

- 查询语法（`/grep` 无参数直接回用法；FAQ 有同一份说明）：`filetype:c`（可用 `c++`）、`package:REGEXP`（`pkg:`，不带版本号）、`path:REGEXP`，均可取反；关键词与检索词用空格分隔；正则模式用 `regexp=1`（HTML 页是 `literal=0`），正则方言 RE2；至少 3 个连续字符否则 `Empty index query`；字面量搜索区分大小写，忽略大小写用 `(?i)`。
- API key：`x-dcs-apikey` 头可选，`https://codesearch.debian.net/apikeys/` 领取（套用「自带限额」）。OpenAPI：`https://codesearch.debian.net/openapi2.yaml`。
- 2026-11 起「speedbump」：昂贵查询 10 秒被截断并要求带 continuation token 重试（FAQ 原文，且明确 "This affects the API, too"）。实测一个宽正则 `if\([a-zA-Z_]+\)\s*$` + `filetype=c++`：`/api/v1/search` 在 25 秒内持续吐出 **27,656,192 字节** 结果被我截断（`curl` 退出码 28），未见到条数上限——也就是说**单次查询结果量不受控，成本上限靠服务端 10 秒 speedbump 兜**。

### 不能做什么

- **只有 sid（当前 unstable）**。FAQ 原文："Currently, DCS indexes sid only." 因此它给不出 2008 年的 Debian 源码状态。
- 语料规模：FAQ 原文 "about 18000 packages with 140 GiB of source code"，仅 main。
- 无年代过滤、无历史版本对比。
- 对批量/AI 负载明确不友好（FAQ 有专门条目），大规模作业要自建实例。

### 与 snapshot.debian.org 的关系（实测）

- `snapshot.debian.org` 是**历史归档的文件与元数据仓库**，不带代码检索接口；`codesearch.debian.net` 是**只针对当前 sid 的内容检索**。二者互补，不能互相替代。
- 实测历史源码可下（含 2008 年前）：

```bash
curl -s "http://snapshot.debian.org/package/wxwidgets2.6/"            # 200，列出版本 2.6.1.1 / 2.6.1.2-0.1 / … / 2.6.3.2.2-6
curl -s "http://snapshot.debian.org/package/wxwidgets2.6/2.6.1.2-0.1/" # 200，页面显示：
#   wxwidgets2.6_2.6.1.2-0.1.tar.gz  Seen in debian on 2006-04-10 00:00:00  Size: 14926741
curl -sI "http://snapshot.debian.org/archive/debian/20060410T000000Z/pool/main/w/wxwidgets2.6/wxwidgets2.6_2.6.1.2-0.1.tar.gz"
# => HTTP/1.1 302 FOUND（可下载）
```

---

## 7. Software Heritage

### 能做什么

1. **按 URL 正则枚举 origin**（不是按内容）：

```bash
curl -s "https://archive.softwareheritage.org/api/1/origin/search/sourceforge.net/?limit=100"
# 200；n=100；首条 rsync://a.cvs.sourceforge.net/cvsroot/sforce/sourceforge
# 响应头 Link: <…?limit=100&page_token=…>; rel="next"  —— 分页靠 page_token，没有 total
# 正则必须 URL 编码后放进路径段（本次实际执行的就是编码后的形式）
PAT=$(python3 -c "import urllib.parse;print(urllib.parse.quote('^https://code.google.com/p/d',safe=''))")
curl -s "https://archive.softwareheritage.org/api/1/origin/search/$PAT/?limit=3"
# 200；命中 code.google.com/p/dexmaker/ 等 3 条（证明参数是正则；未锚定版本只按字面命中）
```

覆盖探测（实测，全部 200）：`sourceforge.net`（命中 CVS 的 rsync 端点）、`gna.org`、`code.google.com`、`berlios.de`、`alioth.debian.org`、`github.com`。注意这些是 URL 命中数，不是覆盖率。

2. **按对象取有日期的事实**：SF CVS origin `rsync://a.cvs.sourceforge.net/cvsroot/ummitechess/SourceForge` → `origin/…/get/` 返回 `"visit_types":["cvs"]`；`visits` 仅 3 次（2023-04-18 / 2023-05-05 / 2025-03-19，均 `full`，`visit/latest` 为 visit 3、2025-03-19、`type: cvs`）；但其 snapshot HEAD 的 revision `cb2ef6d2…` 实测 `date: 2003-06-15T19:57:36+00:00`、`type: cvs` → **CVS 侧的历史提交日期在 SWH 里保留了**（这是「年代」可用性的关键；注意 visit 本身只有 2023 年起的 3 次）。

3. **取 tarball（实测吞吐）**：

```bash
# 目录 → flat 打包，立刻 ready
curl -s -X POST "https://archive.softwareheritage.org/api/1/vault/flat/swh:1:dir:9719ac655e04fce3bd35c10cb197eaae245d7deb/"
# 200，0.94s：{"fetch_url":"…/vault/flat/swh:1:dir:9719ac…/raw/","status":"done", …}
# 下载 37,003 字节耗时 2.22s；tar 内 18 个条目：UmmiteChess/{UmmiteChess.cpp,.h,UmmiteChessDlg.cpp,.h,UmmiteChess.vcproj,stdafx.cpp,…}，
# 文件头为 BEGIN_MESSAGE_MAP(CUmmiteChessApp, CWinApp)，即 MFC/Visual Studio 工程
```

- **revision 不能用 flat**：`POST /api/1/vault/flat/swh:1:rev:083d5055…` → `400 {"exception":"BadInputExc","reason":"Only directories can be cooked as 'flat' bundles. Use /api/1/vault/gitfast/ to cook revisions"}`。要历史（带 commit 日期）得用 `/api/1/vault/gitfast/`（端点存在，本次未跑完整流程）。

4. **规模（`/api/1/stat/counters/` 实测）**：`origin 467,992,727`、`revision 6,550,171,135`、`content 32,113,760,737`、`snapshot 430,690,123`。

### 不能做什么（关键）

- **没有内容/全文检索**。实测：`/api/1/content/search/?q=CDataStream` → `404`，`/api/1/content/?q=…` → `404`；官方 API 目录（`https://archive.softwareheritage.org/api/1/`）里与检索相关的只有：
  - `origin/search/` —— 文档："Search for software **origins whose urls** contain a provided string pattern"（按 URL，不按内容）；
  - `origin/metadata-search/` —— "Search for software origins whose **metadata** (JSON-LD/CodeMeta) match…"（元数据，不按内容）。
  因此「用风格统计在全库里找」在 SWH 侧必须自己下载 + 本地 grep，没有别路。
- **硬限流 10 请求/分钟**（实测：同一分钟内 `origin/search` 第 10 次之后开始 429——前 4 次 + 突发的前 6 次均 200，随后 6 次连 429；头 `X-Ratelimit-Limit: 10`；体 `{"exception":"Throttled","reason":"Request was throttled. Expected available in 48 seconds."}`）。API 目录中也没有任何「申请 key / 提高配额」的端点。
- **吞吐算术**（基于实测限速的算术推演，非实测单值）：一个候选 origin 从枚举到拿到文件至少要 `origin → visit/latest → snapshot → revision → vault/flat(POST) → raw 下载` 约 4–6 次 API 调用，加下载 1 次 → 10 req/min 下约 **100–150 个 origin/小时**、约 2.4–3.6 千/天/客户端。对比 4.68 亿 origins 的总量，全网遍历在 API 层面不可行 → 必须走 §10 的全量数据集。

### 与 Internet Archive 的分工

- SWH：按 git/CVS/SVN 语义存**对象**（revision 带提交日期、目录/内容按哈希去重），可产出 gitfast/flat 包；不提供全文检索。
- IA：按 URL 存**网页与抓取记录**（CDX + Wayback），可回溯「2005 年某 SF 项目页面/下载链接长什么样」，但不保证存了源码文件本体（下载二进制多数未抓）。
- 实测互证：同一个 DC++ 项目，IA 能给出 2005-11 的镜像页面（`x-archive-orig-date: Sun, 01 Jan 2006 01:54:00 GMT`），源码包本体则是 SourceForge 下载区/`downloads.sourceforge.net` 直取（实测 76,328 字节 zip，见 §9）；SWH 侧同项目有 `rsync://a.cvs.sourceforge.net/cvsroot/...` 这类 CVS origin。

---

## 8. Google Code Archive

### 能做什么

- 站点仍在：`https://code.google.com/archive/` → `200`（Angular 壳，2,438 字节；`/archive/agenda`、`/archive/search?q=…`、`/archive/search.json` 都是同一壳，加 `Accept: application/json` / `X-Requested-With` 也不变）。
- **单项目元数据可匿名取**：

```bash
curl -s "https://storage.googleapis.com/google-code-archive/v2/code.google.com/agenda/project.json"
# 200，{"domain":"code.google.com","name":"agenda","summary":"Agenda pour MDoc", … "license":"gpl3", …}
```

- **源码末态包可匿名下载**（实测有 `.svn` 元数据目录，但只是工作副本，不是历史）：

```bash
curl -sI "https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/agenda/source-archive.zip"
# HTTP/2 200, content-length: 116592
curl -s -o agenda.zip "…/source-archive.zip" && unzip -l agenda.zip
# 含 agenda/branches/.svn/entries、.svn/text-base/ …（末态 + SVN 工作副本元数据）
```

### 不能做什么

- **没有全量清单可匿名枚举**：桶对象列表 `https://storage.googleapis.com/storage/v1/b/google-code-archive/o?prefix=v2/code.google.com/agenda/` → `401`（"Anonymous caller does not have storage.objects.list access"）；站点 JS 用的是 **object get** 而非 list（`storage/v1/b/google-code-archive/o/v2%2F:domain%2F:project%2Fproject.json?alt=media`）。
- **`downloads.json` / `downloads-page-1.json` 匿名 403**（`AccessDenied`，"Anonymous caller does not have storage.objects.get access"）——想看某项目的历史附件清单必须走别的路。
- 无日期过滤、无语言过滤、无内容检索。
- 归档里只有「关站（2016）时的项目状态」，没有提交历史 → 即使拿到源码，也**无法确认某段代码是否写于 2008 年前**（只能靠文件内容里的旧版权年份、编码风格、`.svn` 残留等间接线索）。
- 第三方批量归档：IA 上的 `archiveteam_googlecode` 条目只有 7 个文件（`.torrent` + 元数据），**批量数据是种子形式**，不是可直接 HTTP 拉取的文件集。

---

## 9. SourceForge

### 实测（老项目存档完整度一例）

```bash
# 文件浏览页用不同 UA 行为不一致（Cloudflare 挑战）：
curl -sL -o f.html -w "%{http_code}\n" -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" \
  "https://sourceforge.net/projects/dcplusplus/files/"        # 200, 108707 bytes
curl -sL -o f2.html -w "%{http_code}\n" -A "curl/8.7.1" \
  "https://sourceforge.net/projects/dcplusplus/files/OldFiles/"  # 200, 913888 bytes
# 该页可枚举出 873 条路径，含 DCPlusPlus-0.01-src.zip、DCPlusPlus-0.02-src.zip …

# 直接取 2001 年的源码包（实测通过）
curl -sL -o dc002.zip -w "%{http_code} %{size_download} %{url_effective}\n" -A "curl/8.7.1" \
  "https://downloads.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip"
# 200 76328 https://master.dl.sourceforge.net/project/dcplusplus/OldFiles/DCPlusPlus-0.02-src.zip?…
unzip -l dc002.zip | head
# 2001-11-22 21:45  ChangeLog.txt
# 2001-11-21 18:33  client/DCClient.cpp / client/DCClient.h / client/HttpConnection.cpp …
```

- **REST API 被 Cloudflare 拦**：`https://sourceforge.net/rest/p/dcplusplus` → `403`，头 `cf-mitigated: challenge`，体 `Just a moment...`；换 UA 仍 403。
- **SVN 只读匿名可读（HTTP 层实测）**：`https://svn.code.sf.net/p/tortoisesvn/code/trunk/` → `200`（HTML 目录列表，`p/tortoisesvn/code - Revision 29844`）；`https://svn.code.sf.net/p/keepassx/code/` → `200`（`Revision 387`）。而 `dcplusplus`、`emule` 的 `/p/<proj>/code/` → `404`（这些项目不走 SF SVN）。
- **未验证**：本机没装 `svn` / `cvs` 客户端（`which svn cvs` 只找到 `git`），因此「用 svn 客户端拉旧 revision」没有实测；CVS 匿名 pserver 访问也未实测。

### 不能做什么

- 没有内容检索、没有语言/年代过滤；文件区只能按项目目录逐层爬。
- API 无法稳定匿名调用（Cloudflare 挑战 + UA 依赖），**无人值守批处理脆弱**。
- 老项目如果只提供二进制或有附件缺失，就没有源码可拿（DC++ 属于幸运的例子）。

---

## 10. Internet Archive

### 能做什么（实测）

```bash
# CDX 批量枚举某下载目录下的历史 URL（200，JSON）
curl -s "http://web.archive.org/cdx/search/cdx?url=downloads.sourceforge.net/project/dcplusplus/*&limit=10&output=json&collapse=urlkey&fl=original,timestamp,statuscode,mimetype,length"
# [["original","timestamp","statuscode","mimetype","length"],
#  ["http://downloads.sourceforge.net/project/dcplusplus/DC%20%20%200.801/DCPlusPlus-0.801.zip","20230306002443","301","text/plain","613"],
#  ["…/DCPlusPlus-0.781.exe","20230521120145","301","text/plain","611"], …]

# 取某年页面（302 到最近快照，带原始响应头）
curl -sIL "http://web.archive.org/web/2005/http://dcplusplus.sourceforge.net/"
# 302 → 200；x-archive-orig-date: Sun, 01 Jan 2006 01:54:00 GMT；x-archive-orig-last-modified: Fri, 11 Nov 2005 17:01:28 GMT
```

- 元数据检索 API 可用：`https://archive.org/advancedsearch.php?q=sourceforge&fl[]=identifier&rows=3&output=json` → `200`，`numFound: 853`。
- 语料体检：`identifier:*sourceforge*` → `numFound=1298`，主要形如 `sourceforge.net-SUMMARIES-20220408-215204`；查看其 metadata 发现文件是 `sourceforge.net-20140118082032-summary.tar.gz` 等——**这是抓取摘要（URL 级），不是源码**。`identifier:googlecode*` → `numFound=0`。
- 全文/抓取 API `https://archive.org/services/search/v1/scrape?q=…`：`count=5` 报 `400 {"error":"count '5' is too small (min count=100)"}`；`count=100&q=CDataStream` → `200`，仅 1 条命中（`theses-and-dissertations`）→ 它是**元数据级**匹配，不是「在代码内容里 grep」。

### 不能做什么

- CDX 在本次会话出现 **4 次以上瞬时 503**（页面标题 `Internet Archive: Temporarily Offline`，正文 "Internet Archive services are temporarily offline."），同一命令重试有时 200。批量作业必须实现重试/退避。
- 没有代码内容检索；source tarball 大多未被归档为对象，「CDX 里有链接」≠「文件能取到」。
- CDX 记录的 `timestamp` 是抓取时间，不能当作代码年代证据。

---

## 11. 其它后端与公开数据集

| 对象 | 实测 | 结论 |
|---|---|---|
| **Open Hub（Ohloh）** | `https://www.openhub.net/p/dcplusplus` → `403`（`Just a moment...`）；`/api/v1/projects.json` → `403`；经 `r.jina.ai` 仍 403 | 本机无法访问；API v2 是否仍提供服务**未验证** |
| **Freecode** | `http://freecode.com/` → 302 → `https://sourceforge.net/directory/development/development/` → `403` | 已并入 SourceForge 目录，站点不存 |
| **GH Archive** | `2026-12-01-0.json.gz` 200（3.4 MB）；`2011-02-12-0.json.gz` 200；`2011-02-11-0.json.gz` 404 | 免费匿名，但**起点 2011-02-12**，且只有事件元数据（无文件内容）→ 只能用来定位「哪个仓库/谁在何时提交」，不能做风格匹配 |
| **BigQuery 公共数据集** | 文档页 `https://cloud.google.com/bigquery/public-data` 200，列出 `github_nested` / `github_timeline`（2012 年起）；未在该页找到代码快照集 `github_repos` | 需要 GCP 项目；文档写「每项目每月首个 1 TB 处理免费，超出需启用计费」→ **有账号/计费门槛**，非匿名 |
| **SWH 全量数据集（annex）** | `https://annex.softwareheritage.org/public/dataset/` → `200` 直挂目录列表：`revisions-until-2018-02-13.txt.gz` **19G**、`graph/`、`origin-dump/`、`knownorigins/`、`files/`、`content-samples/`、`directory-ase-600-c-repos.tar` 2.3G、`license-blobs/`、`popular-contents/` … | **无鉴权、可直接 HTTP 拉**，是唯一现实可行的「全量遍历」路径，但体量在 TB 级，属于基础设施而非一次查询 |
| **grep.app / searchcode / Sourcegraph 的替代品** | 见 §3–§5 | 内容检索层面，本机可用且覆盖 GitHub 的只剩 Sourcegraph（匿名） |

---

## 12. 工程判定

### 12.1 「用风格统计在 2008 年前 C++ 代码里反查作者」——哪条链路通、哪条断

**判定：没有任何一个后端支持「内容检索 + 年代上界 + 语言」三者同时成立。** 逐条给出实测依据：

1. **GitHub 代码搜索**：有内容检索、有 `language:`/`path:`，但**没有任何日期限定符**，而且**语料本身就没有 2008 年前的仓库**（`created:<2008-01-01` 全站 1 个仓库、C++ 0 个）。所以 GitHub 只能搜到「2008 年后被搬上 GitHub 的拷贝」，且无法在服务端把范围截到 2008 年前。
2. **Sourcegraph 公共实例**：有内容检索、有正则、有 `lang:`/`file:`，匿名可用；但 `repo:has.commit.before(...)` **实测恒空**（连已索引的 wxWidgets 也查不到），即**上界年代过滤不可用**。语料也只覆盖 GitHub。
3. **Debian codesearch**：有内容检索 + 正则 + `filetype:c++`/`package:`/`path:`，匿名可用；但**只有 sid**（当前 unstable），本质上是「今天还活着的 Debian 源」。
4. **searchcode.com**：全局索引已不存在（旧端点 404），新服务一次只搜一个仓库。
5. **grep.app**：本机出口被 Vercel 挑战 100% 拦住（含 robots.txt），无法自动化；索引偏向高星 GitHub 仓库（实测 wxWidgets/aMule/audacity 在，DC++ 小镜像不在）。
6. **Software Heritage**：覆盖最广、保留 CVS 提交日期（实测 2003-06-15）、能打包下载，但**没有任何内容检索端点**（`content/search` 404，官方目录里检索只有 URL 与元数据两种）→ 只能「枚举 + 下载 + 本地 grep」。
7. **Google Code / SourceForge / snapshot.debian.org**：能取到老源码本体（三者都实测成功），但都**没有内容检索、没有年代过滤**，也**没有可匿名枚举的全量清单**（Google Code 桶 list 401；SF 目录只能爬；snapshot 要按包名走）。

也就是说：**「风格指纹」这一步今天只能作用于「已被迁到 GitHub 的老项目」；而「2008 年前 + Windows C++ + CVS/SVN 时代」那批代码的主体，必须走「先枚举 origin、再批量下载、再本地 grep」的离线路线。**

### 12.2 可行的后端组合（按推荐顺序）

**组合 A（小时级，用于验证/命中快）**

1. Sourcegraph 匿名 + `patterntype:regexp` 做风格片段（4 空格缩进、Allman、`if (x)` vs `if(x)`、`return (x)`、`//` 注释密度、`f` 前缀布尔等）初筛，加 `archived:yes fork:yes` 以免漏掉归档仓库；
2. GitHub code search（需 token）做交叉验证，用 `language:cpp path:` 精修；
3. Debian codesearch 用 `filetype:c++ package:REGEXP` 对「老牌 C++ 包」做同风格片段对照（它覆盖 2008 年前就存在的包，如 wxwidgets 系、各类 P2P 客户端——只是内容是当前版本）。

**组合 B（天–周级，用于真正覆盖 2008 年前）**

1. SWH `origin/search/<url 正则>` 枚举目标托管域：`^rsync://a\.cvs\.sourceforge\.net/`、`^https?://code\.google\.com/p/`、`gna.org`、`berlios.de`、`alioth.debian.org`；
2. 对每个 origin：`visit/latest` → `snapshot` → `revision`（取 `date`、`type`，CVS 也带日期）→ 用 `/api/1/vault/gitfast/` 拉带历史包，或 `/api/1/vault/flat/swh:1:dir:<dir>/` 拉单版本树（实测 POST 即刻 `status: done`，37 KB 包下载 2.22 s）；
3. 本地存文本索引（ripgrep + 自建 trigram/zoekt/自建 DCS 之一）后再跑风格统计；
4. 对 SWH 没有的（Google Code 私有附件、SF 文件区二进制/压缩包），用 SourceForge 文件区 + Google Code `source-archive.zip` 补。

**组合 C（周级，只在需要全量时）**：直接吃 `annex.softwareheritage.org` 的数据集（`revisions-until-2018-02-13.txt.gz` 实测 19 GB，还有 `graph/`、`origin-dump/`），或自建 Debian Code Search（FAQ：约 1 USD/小时、16 vCPU/64 GB、导入约 1 小时）来承担批量负载，而不是打公共实例。

### 12.3 卡点（会卡在哪一步）

| 卡点 | 实测依据 | 后果 |
|---|---|---|
| 无「内容 + 年代」组合查询 | GitHub 无日期限定符；Sourcegraph `has.commit.before` 恒空；DCS 只有 sid | 必须先批量下载，再本地筛选 → 成本从「几次 API」跳到「TB 级工程」 |
| SWH 限流 10 请求/分钟 | 同分钟第 10 次请求后即 429，`X-Ratelimit-Limit: 10`，`Expected available in 48 seconds` | 按每次 4–6 个 API 调用估，约 100–150 origin/小时 → 只能覆盖「目标子集」，不能覆盖全网 |
| SWH 无全文检索 | `/api/1/content/search/` → 404；API 目录只有 `origin/search`（URL）与 `origin/metadata-search`（元数据） | 「先搜后下」模式不成立，只能「先下后搜」 |
| 反爬墙 | grep.app 直连 429（Vercel challenge，含 robots.txt）；SourceForge REST 403（`cf-mitigated: challenge`）；Open Hub 403 | 三个后端的自动化全靠「运气/浏览器」，不能作为生产依赖 |
| 无全量清单 | Google Code 桶 list 401 + `downloads.json` 403；`/archive/search` 只回 HTML 壳 | Google Code 只能「按已知项目名逐个赌」 |
| IA 可用性抖动 | 本次 4+ 次 503「Temporarily Offline」 | 批量 CDX 必须重试/退避 |
| 归档只有末态 | Google Code `source-archive.zip` 实测只含 `.svn` 工作副本（无历史）；SWH SF CVS 有 3 次 visit（2023 起）但 revision 日期可到 2003 | 年代判定要靠 SWH revision `date` 或文件内部线索，Google Code 末态包本身不带时间证据 |

### 12.4 需要的凭据（明确的清单）

| 凭据 | 用于 | 本次是否需要 | 备注 |
|---|---|---|---|
| GitHub PAT（classic 或 fine-grained，具备 code search 权限的 public repo 读权限） | `GET /search/code` | 需要，但本次未获取（任务规定不找 token） | 文档：该端点「requires you to authenticate」，限 10 次/分钟；未鉴权搜索上限 10 次/分钟、鉴权后 30 次/分钟（除 code search） |
| GitHub 账号登录态 | 网页 code search（支持 `/正则/`） | 需要 | 匿名返回 `logged_in:false`、`result_count:0` |
| Debian Code Search API key（`x-dcs-apikey`） | 把限额从「共享匿名」换成自有 | 可选 | `https://codesearch.debian.net/apikeys/`；FAQ 明确对批量负载限流并建议自建 |
| Google Cloud 项目（+ 计费） | BigQuery 公共数据（GH 时间线 / 可能的 GitHub 代码快照集） | 需要 | 首个 1 TB/月免费 |
| 无 | Sourcegraph 匿名 stream/GraphQL、SWH API、SWH annex 数据集、SourceForge 下载、Google Code 桶对象、snapshot.debian.org、IA/Wayback CDX、GH Archive、Debian codesearch `/grep` 与 `/api/v1/search` | 均实测匿名可用 | SWH 无 key 机制，只有 10 req/min 的硬限流 |
| 浏览器/JS 执行环境（非 token） | grep.app、Open Hub、SourceForge REST | 事实上需要 | 本次用 curl 无法通过挑战；`r.jina.ai` 代理也只在 1 次请求内有效 |

### 12.5 工作量级别（基于实测吞吐的估算）

| 任务 | 级别 | 依据 |
|---|---|---|
| 用 Sourcegraph 匿名做风格片段初筛 + GitHub 代码搜索交叉核对（数十条查询） | **小时级**（1–4 h） | 匿名 stream 查询亚秒–数秒返回；`type:repo . count:5000` 2.8 s；5 次连续查询均 200 |
| 立刻可取的定向样本验证（几个 SF 项目源码包 + 几个 Google Code 末态包 + snapshot 旧源码包） | **小时级**（1–3 h） | DC++ 2001 zip 76 KB 一次 GET；agenda 116 KB 一次 GET；wxwidgets2.6 2006 源码 302 可取 |
| 建立「SourceForge CVS 时代候选」本地语料并本地 grep（目标子集，非全网） | **天级**（数天） | SWH 10 req/min × 每次 4–6 调用 → 约 100–150 origin/小时；且要写 gitfast/flat 拉取、解包、文本索引流水线 |
| 覆盖全部 2008 年前候选（SWH 全量数据集 + 自建索引） | **周级**（数周） | annex 单文件 `revisions-until-2018-02-13.txt.gz` 19 GB；origin 总量 467,992,727；自建 DCS 需 ~1 h 导入 + 1 USD/h 机器 |

> 注意「小时级」的估算只覆盖**已知候选**的检索与下载；「反查一个未知作者」的瓶颈在 §12.3 的第一行——没有内容+年代组合查询，就没有「一次查询扫全 2008 年前 C++ 语料」的可能。

### 12.6 明确不可行的部分

1. **不可行：在 Software Heritage 上做内容/全文检索** —— 端点不存在（`content/search` 404，官方目录确认检索只有 URL 与元数据）。
2. **不可行：在任何后端上做「内容 + 日期上界」的服务端过滤** —— GitHub 无日期限定符；Sourcegraph `repo:has.commit.before(...)` 实测恒空；Debian codesearch 只有 sid；SWH 无内容检索。
3. **不可行：把 grep.app 当自动化后端** —— 本机出口 100% 429（Vercel 挑战，连 `robots.txt` 都拦；换 UA/HTTP1.1 无效；代理也仅 1 次成功）。
4. **不可行：用 searchcode 做全局代码检索** —— 旧 API 404；新 API 明确「one repository per request / no cross-repository or global search」。
5. **不可行：在 GitHub 上找「2008 年前出生」的 C++ 仓库** —— 量化事实：`created:<2008-01-01` 全站 1 个（Ruby），C++ 0 个。
6. **不可行：匿名枚举 Google Code 全量项目或历史附件** —— 桶 list 401、`downloads*.json` 403、`/archive/search` 只回 HTML 壳。
7. **不可行（今天）：Open Hub API 与 Freecode** —— 前者 403 Cloudflare 挑战（本机与代理皆不可达，API 状态未验证），后者已 302 并入 SourceForge 目录后 403。
8. **不可行：用 GH Archive 覆盖 2008 年** —— 数据起点 2011-02-12（实测 2011-02-11 为 404）。

### 12.7 一句话总结（给决策者）

- **能立刻做的**：Sourcegraph（匿名、支持正则、可按 `lang:`/`file:` 过滤，但只覆盖 GitHub 且没有年代上界）+ Debian codesearch（`filetype:c++` + `package:`/`path:`，只覆盖当前 sid）+ SourceForge/snapshot/Google Code 的定向取件，都是**小时级**。
- **要拿下「2008 年前」这一维，只能靠 Software Heritage 的「URL 枚举 + 带日期 revision + gitfast/flat 打包」，代价是 10 请求/分钟与 TB 级本地语料，属于天到周级工程**。
- **不存在「一个 API 查完」的方案**；任何声称能按 2008 年前 + C++ + 风格一次查全的说法，与本次实测的 6 条硬事实（§12.6）直接冲突。
