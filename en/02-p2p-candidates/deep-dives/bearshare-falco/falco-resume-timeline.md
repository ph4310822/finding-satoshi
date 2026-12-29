# Vincent Falco Resume Timeline Verification (Closing Shortlist Gap #4: Birth Year and Location)

The previous round wrote the conclusion of `falco-verification.md` as "birth year unverified, location unverified." This round actually opened the two primary-source materials explicitly named in §"Unresolved Gaps" #4 of the shortlist: **Falco's own 2017 resume PDF** and **the contemporaneous 2001 Wired profile**. There is still no official record of his birth year, but primary-source timelines allow it to be **narrowed to 1970–1971**; his location is directly given by contemporaneous 2001 media as **Miami Beach, Florida (UTC-5)**.

## 1. The Resume Itself (Evidence Grade A: Self-Authored Document)

- URL: <https://vinniefalco.github.io/2017_12_27%20Resume%20for%20Vinnie%20Falco.pdf> (linked directly from the `vinniefalco.github.io` homepage)
- File characteristics: PDF `CreationDate D:20171227173222-08'00'`, `Producer` is LibreOffice 5.3, consistent with the filename date 2017-12-27 → not a retrospective forgery.
- The contact address line reads `13428 Maxella Ave #543, Marina del Rey, CA 90292` (current residence), and the phone `(305)` area code = **Miami/Florida** (retained from his previous location).
- Opening line: "To offer my **35 years** of computer programming experience…" (as of 2017).

## 2. Resume Career Timeline (Item-by-Item Transcription)

| Period | Role / Company | Key Points from Resume Text |
|---|---|---|
| **1983–1989** | Student, **Ransom Everglades** (Miami private preparatory school) | "Attended the private school, ranked number 1 of national college preparatory schools, **for 6 years**" |
| **1989–1990** | Student, **Georgia Institute of Technology** | "Self-taught C, UNIX, TCP/IP, and shell scripting"; added features to MUDs on campus Sequent/Sun machines |
| **1990–1994** | Programmer, **Softsync, Inc.** | Converted single-user Macintosh accounting software into AppleTalk multi-user software |
| **1994–1997** | C++ Programmer, **Deneba Systems** | Canvas (Macintosh + **Windows** desktop publishing), "Wrote over one million lines"; imaging algorithms, UI, CMYK mathematical models, Photoshop plugin host |
| **1997–1998** | Owner, **Gamespring, Inc.** | Three-person company; most of the code for DungeonCraft (top-down RPG) |
| **1998** | C++ Programmer, **SoftwareSilo.com** | Windows client + multithreaded server, real-time stock quotes, IIS/ISAPI |
| **1999–2000** | C++ Programmer, **Maxim Group** | IBM **ViaVoice** maintenance; VirtualBank frontend and backend; VITAS Health legacy systems |
| **2000–2005** | Owner, **Free Peers, Inc.** | "**Wrote BearShare** and managed a team of 10 developers"; "Twenty million dollars gross revenue over product lifetime" |
| 2009–2013 | Owner, One Guy Group | DJ performance audio software |
| 2013–2017 | Team Leader, **Ripple Labs** | rippled; hiring, architecture, refactoring, testing |
| 2017– | President, **The C++ Alliance** | Non-profit C++ advocacy organization |

**The education record lists only one year at Georgia Tech (1989–1990), with no degree line** — i.e., no CS degree and no PhD, consistent with the profile of "no academic track, self-taught engineer" (Falco himself writes "Self-taught" in his resume).

## 3. Birth Year Convergence (Inferred, Not a Verified Birth Record)

Three mutually independent anchors:

1. **Ransom Everglades 1983–1989, 6 years total**: A 6-year U.S. prep school corresponds to grades 7–12 (approx. ages 12–18) → born in 1970 or 1971.
2. **Georgia Tech 1989–1990** (first year of undergraduate study) → approx. age 18 in 1989 → born in 1970/71; first job in 1990 at approx. age 19–20.
3. **"35 years of programming experience" (2017)** → start year approx. 1982; combined with the shortlist note "started on an Apple II+ in 1982," approx. age 11–12 in 1982 → born in 1970/71.

```text
Current working figure: Vincent Falco birth year ≈ 1970–1971 (inferred value corroborated by three primary-source timelines, not an official birth record)
```

**Significance**: Falls within the profile's **1965–1978** hard threshold, and belongs to the generation that "learned C/UNIX in adolescence and began writing commercial Win32/Mac desktop software around age 20." Previously written only as "~1969–73 (est.)," the range is now narrowed by half and backed by three independent anchors.

## 4. Location / Time Zone (Evidence Grade B: Contemporaneous 2001 Media)

[Wired 2001-10 "People / Bear Marketing"](https://www.wired.com/2001/10/people-27/) original text (transcribed from opening the page directly in this round):

- "Vinnie Falco is **author** of the world's most popular Gnutella-based file-swapping program, BearShare";
- At the time, BearShare "boasts more than **5 million users**";
- "BearShare's **five-person** parent company, **Free Peers, in Miami Beach, Florida**".

Combined with the `(305)` phone area code on his resume, the conclusion is: **2000–2005 in Miami Beach, Florida → U.S. Eastern Time UTC-5**. This falls in the "**UTC-5 best fit**" tier under shortlist hard threshold 3, and is more specific than the previous "United States (East Coast)."

The same article also provides contemporaneous verbatim quotes from Falco himself (usable as prose samples, not code fingerprints):

> "Of all the file-swapping companies out there, we're the only one that's self-sufficient."
> "Look, the basic premise is that we're developing this free software, but we'd like you to look at a few words from our sponsors."

(In 2001 he was talking about business models and pop-under ads, not cryptography or anonymity — **low cypherpunk affinity**, the opposite of Rohrer's anonymous encryption track.)

## 4b. Original Launch Announcement (2000-12-04, Evidence Grade B: Contemporaneous Primary Usenet Post)

[alt.gnutella post "BearShare Gnutella Client for Windows"](https://groups.google.com/g/alt.gnutella/c/7SmZ6woM7iY/m/Ry8Pd1HmywoJ), posted **2000-12-04** (matching the shortlist's "2000-12-04 initial release"), signed with a FreePeers email address that was anonymized at the time. Key points:

- "FIRST official BearShare version release by **FreePeers.com**";
- "**In development for over three months**" → project start around **September 2000**;
- Falco's first-person verbatim quote: **"I created BearShare for users looking for the Gnutella client of their dreams"**; "Everyone has been silently waiting for a program like this. This is server-room quality code delivered directly to your desktop at no cost. Other clients may give you freedom, but only BearShare gives you the POWER to share."
  - The announcement refers to him as **"founder and sole developer for FreePeers"** (as of 2000 it was a **solo** development effort, only later expanding to the 10-person team mentioned in the resume);
- **First-party statement on the tech stack** (this material is currently the closest to "Falco himself stating what he wrote"): "The **network subsystem, written in pure C++** and encapsulated in a separate **.DLL** file called the **FreePeers Agent**, uses **multiple efficient threads of execution without the need for blocking or waiting** as is typical in other programs or languages (like Java)."
- Feature list (BBS-style, no encryption): search re-routing, multiple active searches, resume, **bandwidth barrier detection**, Clip2 DSS host list, filters, progress display, etc. — all throughput/reliability engineering, **with zero mention of encryption, anonymity, or cryptography**.

**Net takeaways**: ① The launch date and "over three months of development" are supported by a contemporaneous primary-source post; ② "pure C++ network subsystem + separate DLL + multithreaded non-blocking" is a **technical statement from Falco himself** (though it still does not state which library was used for the GUI, and **"does not use MFC" still has no primary-source statement**); ③ adds one more 2000 prose sample from Falco (consistent in tone with the 2001 Wired article and 2017 resume: confident, marketing-oriented, fond of words like "quality/performance/POWER").

## 4c. freepeers.com Official Website Archive (Supplementary Corroboration, Evidence Grade B)

[The Wayback 2002 snapshot of the Free Peers, Inc. homepage](https://web.archive.org/web/20020523013811/http://www.freepeers.com/) states first-party:

- "**Incorporated in the State of Florida**" → consistent with Wired's Miami Beach; **the state of incorporation also confirms Florida (UTC-5)**;
- "The first product, **BearShare**, creates a file sharing network built on **Gnutella**. It uses the **FreePeers Agent** to eliminate dependencies on authoritative servers." → mutually corroborates the "FreePeers Agent" DLL from the launch announcement;
- The mission statement consists entirely of commercial/social vision ("will forever change human interaction, revenue models for digital media, and copyright law"), **still with zero cryptography/zero anonymity**.

## 5. Two Items Still Unfilled

### 5.1 "No MFC / No Exceptions" Still Lacks a First-Hand Verbatim Quote

Row 3 of Shortlist Tier A marks `Win32 C++, deliberately no MFC, no exceptions` as **[U Verbatim Quote Pending]**. The following attempts were made in this round, **none of which obtained the original text of Falco stating this himself**:

- Direct searches for Falco + BearShare + "no MFC""no exceptions""no RTTI""Win32 API": returned only his resume PDF, the Slyck 2006 settlement thread, the CppCast 86 page, and the Boost mailing list;
- On `lists.preview.boost.org`, the thread `Re: [boost] A question for folks here` failed the TLS handshake, so the body text was not retrieved;
- The 2006 Slyck settlement report only confirms roles (`Vincent Falco (CEO and developer)` and `Louis Tatta (developer)`), without touching on the GUI toolchain.

**Conclusion: BearShare's GUI toolchain (Win32-only / WTL / custom-drawn / MFC) remains unverified**, and "deliberately avoiding MFC" cannot be treated as a verified fact—and this exact point happens to be the key divergence in whether Falco matches the profile (wxWidgets route, non-MFC) "verbatim."

### 5.2 BearShare Binaries Still Not Obtained (Three New Failed Paths This Round)

1. **Wayback CDX (`bearshare.com` domain, `*.exe`)**: Entries exist in the index (`bs225.exe`, `BS226.exe`, `BSPRO260promo.exe`, `BSLITE460b10.exe`, `BearShareInstall.exe`, etc.), but **after adding the `statuscode:200` filter the result is empty** → these `.exe` crawls have no downloadable content. Fetching directly by timestamp via `.../id_/` all returned 404 HTML.
2. **Searching "bearshare" on archive.org**: The only standalone software item `BearShare_3KlM5D` ("BearShare 5.2") has the file `bearshare_2025_049.zip`, which contains `bearshare_2025_049.msi`. After extraction (reading OLE streams with olefile → finding `MSCF` → unpacking with cabarchive), 4 members were obtained: `main_service_exe` (9.35 MB), `action1_remote_exe` (1.60 MB), `a1_7z_dll_file`, and `a1_sas_dll_file`; `strings` shows bundler installer artifacts such as `MSI file '{}' does not contain the required ProductName property.` → **This is a 2010s adware bundle, not the Free Peers-era BearShare binary itself**, and cannot be used as evidence of Falco's code or toolchain. **This is a provenance trap identified in this round**, which must be written into the record so subsequent rounds do not misuse it.
3. CDX queries for `download.bearshare.com` and `freepeers.com` did not return results this round (Internet Archive reported "Temporarily Offline" at the time), left for future retry.

If an early BearShare PE is obtained in the future, it can answer two questions at once: whether the import table contains `MFC42.dll` (verifying "no MFC"), and the linker version (MSVC 6 / .NET era positioning). **Until then, BearShare and Falco can only remain at "product-level provenance + authorship" and cannot undergo individual code fingerprinting.**

## 6. Net Impact on the Profile

| Hard Gate | Previous Status | After This Round |
|---|---|---|
| 1 Timeline (Established P2P pre-2008-01) | ✓ BearShare 2000-12/2001 | ✓ Unchanged (resume self-reports writing BearShare 2000–2005) |
| 2 Windows Desktop C++ | ✓ Product-level; GUI toolchain [U] | Unchanged; "no MFC" **still lacks a verbatim quote** |
| 3 Timezone | "US (Eastern)" | **✓✓ Miami Beach, Florida = UTC-5 (matches the profile's closest tier verbatim)** |
| 4 Birth Year 1965–1978 | "~1969–73 (inferred)" | **✓ ~1970–1971 (three first-hand timelines converge)** |
| 5 Cypherpunk Literacy | Low (unverified) | Low (2001 contemporaneous quote discusses ads and self-sufficiency, not encryption/anonymity) |
| 6 Low Public Exposure | ✗ Extremely high in later years | Unchanged (2001 already had a Wired profile article; post-2017 highly public in the C++ community) |

**In one sentence**: On the "person" side, Falco (generation, timezone, solo-led commercial Windows C++, self-taught without a degree) now fits the profile closer than anyone on the list except Rohrer; what still blocks him is "**not a single line of contemporaneous code**," and after this round there are almost no new obtainable paths for that item (the source code was transferred to iMesh along with the 2006 settlement and was never open-sourced).

## 7. Citations from This Round

- <https://vinniefalco.github.io/2017_12_27%20Resume%20for%20Vinnie%20Falco.pdf> (Resume, A)
- <https://www.wired.com/2001/10/people-27/> (Wired 2001-10 profile article, B, location + role + contemporaneous quote)
- <https://web.archive.org/web/20120121172308/http://www.slyck.com/news.php?story=1176> (2006-05 settlement, developer role, B)
- <https://web.archive.org/web/20120212062738/http://www.slyck.com/forums/viewtopic.php?t=22181> (Slyck forum 2006-05-05 post, B: names Falco / Louis Tatta; **BearShare source code and other IP were transferred out as part of the settlement and never open-sourced**)
- <https://archive.org/details/BearShare_3KlM5D> (Modern bundle, **excluded**)
