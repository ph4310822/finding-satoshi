# Satoshi Nakamoto Profile (Based on: Public Conversations + Public Statements + Code Style)

> Methodology: Entirely based on reproducible public corpora. All numbers were computed by myself; inferred parts are marked separately.

## 0. Source Corpora

| Corpus | Scale | Timeframe | Source |
|---|---|---|---|
| All bitcointalk posts | **539 posts / 39,146 words** | 2009-11-22 → 2010-12-12 | Page-by-page scrape of bitcointalk profile post pages (27 pages) |
| Cryptography Mailing List emails | 18 emails / 5,199 words (quotes stripped) | 2008-10 → 2009 | metzdowd.com pipermail archive |
| Whitepaper | 3,420 words | 2008-10-31 | Nakamoto Institute full text |
| Bitcoin v0.1.0 source code | 26 files / 19,846 lines (16,220 non-blank) | 2009-01 | cdn.nakamotoinstitute.org |

---

## 1. Writing Fingerprints (Hard Data, Directly Usable for Exclusion)

| Feature | Measured Value |
|---|---|
| **Double space after periods** | Forum posts **96.1%** (2,063 out of 2,147 sentence boundaries use double spaces); emails 94.8% |
| Contraction usage | **28.3 / 1,000 words**; `it's` 216 times vs `it is` 21 times |
| Average sentence length | 17.1 words (median 15) — short, declarative sentences |
| Spelling | **Mixed UK/US**: `colour`/`favour`/`neighbour` coexist with `color`/`realize`/`recognize`/`program`; -ize 51 times vs -ise 27 times |
| Hyphenation preference | `e-mail` **9 / 9 times** (never wrote email); `peer-to-peer` is hyphenated |
| Dashes | **No em dashes**; uses ` -- ` (8) and ` - ` (4); ellipses are always `...` |
| its / it's misuse | **0** suspected misuses detected |
| Grammatical person | First-person singular dominant: `I` 513 vs `we/our/us` 195 |
| Tone markers | `sorry` 9, `please` 28, `probably` 38, `I think` 38 (hedged, avoids absolute claims) |
| Discussion habits | 150 `Quote from:` point-by-point quoted replies; directly names files in body text (`.cpp/.h` appears 40 times) |
| Post length distribution | Median **52 words**; 35% of posts ≤25 words (predominantly ultra-brief replies) |

**Conclusion**: In the whitepaper, the register is clean academic prose (0 contractions, `we` 10 times, `I` 0 times); on the forum, it is a short-sentence, double-spaced, contraction-heavy, colloquial engineering register. **Switching effortlessly between both registers** indicates formal training in academic writing.

---

## 2. Communication Persona

- **Tech-first, minimalist**: Median 52 words, 1/3 of replies under 25 words; no small talk, no preamble.
- **Restrained and candid**: When asked to write documentation, stated plainly — "…the usage documentation is in the help string. **Sorry to be a wet blanket.**" (2010-07-16)
- **No arguing, no entanglement**: Did not respond to personal attacks or questioning; discussed only technical matters.
- **Risk-averse, anti-heroic**: On 2010-12-11 regarding WikiLeaks — "It would have been nice to get this attention in any other context. WikiLeaks has kicked the hornet's nest, and the swarm is headed towards us." (He wanted a low profile, not a movement)
- **Engineering conservative**: Preferred shipping small incremental releases first — "There's more work to do on DoS, but I'm doing a quick build of what I have so far in case it's needed, before venturing into more complex ideas." (This was his **last post**, 2010-12-12)
- **Zero response to identity topics**: Across 539 posts, not a single one mentioned who he was, where he was, or what he did.

---

## 3. Knowledge Structure and Tech Stack (Measured from Code)

| Dimension | Evidence |
|---|---|
| Language | C++, all 26 files are `.cpp/.h`, **0 `.c` files** |
| GUI/Platform | **3,671 wxWidgets references**, 39 Win32 API calls, MSVC `#pragma`, `#define _WIN32_WINNT 0x0400` (targeting the Win95/NT4 generation); **0 MFC references** |
| Standard & External Libraries | STL 355 (primarily map/vector/multimap/string), Boost 15 (minimal), **OpenSSL 133** (BN/ECDSA/EVP/SHA/RIPEMD) |
| Hand-rolled Low-level Code | Custom serialization (serialize.h 1,152 lines), script interpreter (script.cpp 1,128 lines), networking stack (net.cpp/net.h ~1,900 lines), big-number wrapper (bignum.h) |
| Error Handling | 102 `throw/try/catch` occurrences + 73 custom `error()` calls + 229 `printf` calls (hybrid style) |
| Comment Density | Comment lines account for **8.0%**, with **`//` overwhelmingly dominant** (`/* */` 25 times vs `//` 4,145 times) |
| Code Organization | Largest single files: `ui.cpp` 3,229 lines, `main.cpp` 2,661 lines; monolithic `headers.h`; predominantly global/free-function style |
| Formatting | 4-space indentation (**0 tabs**), `if (x)` without inner spaces inside parentheses, `return x` without parentheses, function braces on their own line, `NULL` instead of `nullptr`, raw pointers, **no `namespace`** |
| Naming | C-prefixed class names (76 total: `CBlock`/`CTransaction`/`CNode`…), Hungarian prefixes `n`/`str`/`psz`/`map`/`m_`, **boolean `f` prefix** (`fFound` 139 occurrences), lowercase pointer names `pnode` |
| Toolchain | Release package includes **both `makefile.vc` and MinGW makefile + `mingwm10.dll`** → he had hands-on experience with both toolchains |
| Domain Knowledge | Cryptography (ECDSA/SHA256/RIPEMD/PoW/Merkle/timestamp chain/SPV proofs), P2P networking (broadcast, topology, DoS, Sybil intuition), monetary theory (cites Hashcash, b-money; discusses seigniorage, deflation, trust minimization) |

**One-sentence summary**: **A 2000s Windows desktop C++ veteran (wxWidgets track, not MFC), who also possessed the independent researcher caliber in cryptography and monetary theory to single-handedly complete design, coding, formal reasoning, and documentation.**

---

## 4. Behavioral Patterns: Timing and Cadence

- **Posting hours (forum clock)**: Peaks at 16:00–18:00 (45/65/65 posts) and 21:00–23:00 (55/46/42), **nearly blank from 05:00–13:00** (3/3/1/3/5 posts) → sleep window roughly 05:00–13:00 UTC → **best matches a UTC-5 to UTC-6 (North American Eastern/Central) schedule**.
- Email timestamp distribution is consistent (concentrated in 16:00–22:00 UTC, blank in 07:00–14:00).
- **Solo project**: Shipped from v0.1 (2009-01) all the way to 0.3.19 (2010-12), handling releases, documentation, forum Q&A, and PRs all by himself; Gavin was only frequently mentioned much later (27 times) — it was "one person + a handful of helpers".
- **Clean exit**: Last post on 2010-12-12 → disappeared from the forum; 1.1M BTC never moved. **This was not a passion project, but a handoff-ready, cleanly severable project.**

---

## 5. "Screening Criteria" Mapped to Code and Text

**Must Match (Hard Criteria)**
1. Double space after periods (96%, strongest single indicator)
2. 4-space indentation, `if (x)`, `return x`, predominantly `//` comments, C-prefixed class names, `f`-prefixed booleans, `NULL`, raw pointers
3. Windows desktop C++ (2000s), with **wxWidgets or similar GUI framework experience > MFC experience**
4. Able to understand/implement cryptographic primitives (OpenSSL API level) + hand-roll serialization/networking stacks
5. Familiar with the b-money / Hashcash lineage + monetary economics vocabulary (inflation, seigniorage, trusted third parties)
6. UTC-5/-6 schedule, active at night
7. Expression style: short sentences, minimal pleasantries, hedged phrasing like `I think`/`probably`, avoidance of personal topics

**Largely Disqualifying**
- Tab indentation, `if ( x )`, `BOOL bFoo`, em dashes, writing "email" instead of "e-mail"
- East Asian/Australian timezone schedules
- Inability to write low-level networking or cryptography code
- Extroverted public persona (frequent speaking engagements, high-frequency Twitter use, public debates)

---

## 6. Items That Must Be Marked "Unknown"

- Nationality / native language: Mixed UK/US spelling only indicates "native-level English" and is insufficient to pinpoint a country
- Educational background, professional identity: No direct evidence whatsoever
- Whether he actually developed on Windows: Traces of wxWidgets + MinGW + MSVC coexist; he may also have cross-compiled on Linux
- Why he stepped away, why the coins remain unmoved: No evidence; all explanations are speculative interpretations

---

## 7. Birth Year Estimation

### 7.1 Direct Evidence: None

| Source | Observed Finding |
|---|---|
| bitcointalk profile (scraped directly in this analysis) | **Age: N/A**, Location blank, Gender blank; Registered 2009-11-19, **Last Active 2010-12-13**, Posts 575, Activity 364 |
| P2P Foundation member page (four Wayback snapshots: 2010-07-02 / 2010-08-15 / 2011-03-17 / 2011-05-20) | Contains only **"Male · Japan"**, with **no birthday or age field** (nor does the page contain "1975"/"April 5") |

**Most widely circulated claim**: "Born April 5, 1975" — attributed to the **P2P Foundation registration profile** (based on which various sources calculate age 37 in 2012, 46 in 2021, and 50 in 2025; see [Nasdaq 2021](https://www.nasdaq.com/articles/today-bitcoins-satoshi-nakamoto-turns-46-2021-04-05), [Binance Square](https://www.binance.me/en/square/post/22510511046593)).
**However, I cannot find this field in the archived snapshots**, and "Japan" in that same profile contradicts his measured activity schedule (posting peaks at 16–18h and 21–23h UTC, nearly blank at 05–13h → UTC-5/-6, whereas Japan is UTC+9) → this profile looks more like **cover information**. 1975-04-05 can only be treated as "community convention", not evidence.

### 7.2 Independent Inference (Using Only Data Measured in This Round)

| # | Evidence | Points To |
|---|---|---|
| 1 | **Double space after periods 96.1%** (2,063 of 2,147 forum sentence boundaries) | Typewriter-era / pre-1995 typing training → suggests birth before the late 1970s |
| 2 | **C++98 dialect**: 0 C++11 features (no `nullptr`/`auto`/lambdas); template `> >` 21 times vs `>>` 0 times; `printf` 229 times vs `iostream` 1 time; `auto_ptr` 2 times; `NULL` + raw pointers | Formative coding period in 1995–2002 → born roughly ≤1980 |
| 3 | Platform traces: MSVC `#pragma warning`, `_WIN32_WINNT 0x0400` (targeting the Win95/NT4 generation), wxWidgets | Veteran of the 2000s Windows desktop stack |
| 4 | Academic literacy: LaTeX whitepaper; references include Merkle 1980, Haber–Stornetta 1991/1993/1997, Massias 1999, Dai 1998, Back 2002, **Feller 1957 *An Introduction to Probability Theory and Its Applications*** | Graduate-level reading in cryptography and probability literature already in the 1990s |
| 5 | Crypto Wars discourse: 2008-11 email "We can win a major battle in the arms race and gain a new territory of freedom for several years." | An adult during the 1993–1999 Crypto Wars |
| 6 | Behavioral side: Full-time solo work in 2007–2010, no public income, able to walk away cleanly | More like a 30–40-year-old professional with savings than an enrolled student |

### 7.3 Conclusion

> **Most likely born circa 1965–1978, with a median estimate of 1971–1975** (wide interval 1962–1980).
> → Roughly **30–43 years old** when publishing the whitepaper in 2008; roughly **48–61 years old** in 2026.
> → Birth **after 1985** can be largely ruled out (the combination of double spacing + zero C++11 + 1990s graduate-level literature literacy is virtually impossible).
> → Confidence: **Low-to-medium**. This is an inference from "era-specific training traces", not a record.

**Consistency check**: The circulating date 1975-04-05 falls right in the middle of this inferred interval; conversely, this suggests that even if that profile was cover information, he may have chosen a birth year close to his actual one when filling in the birthday.
