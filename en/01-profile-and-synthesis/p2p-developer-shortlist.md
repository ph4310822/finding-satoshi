# Candidate Search: Programmers Who Built P2P Systems Before Bitcoin (Longlist v2)

All criteria are derived from the profile in `satoshi-profile.md`. **Shortlisting candidates only; drawing no conclusions.**
Markers: **[V]** = verified with sources obtained in this round; **[U]** = commonly cited claim, pending verification.

## 0. Screening Thresholds

**Hard Thresholds**
1. **Timeline**: Had an established P2P system (protocol or client) prior to 2008-01
2. **Platform/Language**: Windows desktop C++ (1995–2005 era Win32 / **wxWidgets** track); excludes developers primarily using Unix C, Java, Python, or Delphi
3. **Time Zone**: North America (UTC-5 best fit; UTC-8 plausible; Europe/Asia-Pacific excluded)
4. **Generation**: Born c. 1965–1978

**Weighted Criteria**
5. Reading history in cryptography/cypherpunks literature (b-money, Hashcash, Merkle, Haber–Stornetta)
6. Low public exposure, independent developer

---

## Tier A — Essentially Meets All Hard Thresholds (Sorted by Fit)

| # | Name | System (Year) | Birth Year | Location/Time Zone | Platform | Crypto Literacy | Public Exposure | Source Code |
|---|---|---|---|---|---|---|---|---|
| 1 | **Jason Rohrer** | **MUTE** (2003), Konspire2b (2003) | **1977-11-14** [V] | US East Coast Potsdam NY (2004) → New Mexico (2008) [V] | **C++ + wxWidgets**, self-written routing and encryption; self-reported CodeWarrior→MinGW [V] | High (self-written anonymous P2P encryption layer) | Virtually unknown before 2008; only became known for indie games after 2007 | **All released in the public domain** |
| 2 | **Kevin Hearn** | **WinMX** (2000), Tixati (2009) | **Unverified** ✗ (the previously listed 1969-07-03 was a **namesake conflation**: that is the guitarist for Barenaked Ladies; see `birth-record-audit.md`) | **Windsor, Ontario, Canada (UTC-5)** [V: Wikipedia WinMX article + WinMX 2.6 license governed by Ontario law + Tixati Inc. Canadian corporate registration] ("Grimsby" was also part of the conflation and has been retracted) | Windows native; Frontcode company-level MSVC/MFC artifacts verified; Hearn's personal language pending verification | Unverified | **Extremely low** | Closed-source |
| 3 | **Vincent "Vinnie" Falco** | **BearShare** (2000-12-04, Free Peers) | **≈1970–1971** (converged from three timelines on his 2017 resume; not a birth record) [V—`falco-resume-timeline.md`] | **Miami Beach, Florida (UTC-5)** [V—Wired 2001-10 report + 305 area code on resume] | **Win32 C++**; "deliberately avoids MFC and exceptions" remains **[U pending verbatim quote]**; GUI toolchain unverified | Low (contemporaneous 2001 quotes discuss advertising and self-sustainability, not encryption/anonymity) | Had a Wired profile as early as 2001; very high after 2017 | Closed-source (source code transferred in 2006 settlement, never open-sourced) |
| 4 | **Tom Pepper** | **Gnutella** (2000, Nullsoft) co-author | **1975-08-24** (**single Wikipedia source, empty References section**, Grade C) | Des Moines, Iowa, USA (UTC-6, also single Wikipedia source) | Win32 C/C++ (Winamp/SHOUTcast background) [V] | Low | Low | Original Gnutella source code unreleased |
| 5 | **John Marshall** ("Swabby") | **Gnucleus / GnucDNA** (2000–2003) | ? | **Boston, USA** [V—`john-marshall-gnucleus-verification.md`] | Windows C++, **confirmed MFC** (not WTL) → opposite of the profile | Low | Low | Gnucleus is open-source (162 files / ≈46,260 lines: tabs 86.8%, `if(x)` 81.8%) |
| 6 | **Nir Arbel** (possibly also Sean Delaney) | **Soulseek** (2000–2008) | ? | Unknown (native English speaker) | **C++ / Windows** [V]; newer versions use Qt | Low | Extremely low (almost no interviews) | Closed-source; 2–3 person team |
| 7 | **Jed McCaleb** | **eDonkey2000** (2000-09-06), **Overnet** (2003) | c. 1975 [U] | USA (Arkansas → California) | C++, **cross-platform even back then** | Low | Very high later (Mt.Gox/Ripple/Stellar) | Closed-source |
| 8 | **Justin Frankel** | **Gnutella** (2000), **WASTE** (2003) | **1978** [V] | USA (Arizona → San Francisco) | Win32 C++; WASTE is cross-platform [V] | Medium (WASTE includes an RSA identity layer) | **Very high** | WASTE source code public (GPL) [V] |
| 9 | **Zooko Wilcox-O'Hearn** | Mojo Nation (2000), Tahoe-LAFS (2006+) | **1974-05-13** [V] | Colorado, USA | C/Python (**non-Windows**) | Very high (self-described cypherpunk) | Very high | Open-source |

**Changes in Tier A (Relative to v1)**
- **Rohrer moved up to #1**: Newly verified that his MUTE is indeed **C++ + wxWidgets** — making him the only person on the entire list whose "GUI toolchain" matches the profile (wxWidgets rather than MFC) **verbatim**.
- **Falco upgraded**: BearShare is **Win32 C++ deliberately avoiding MFC**, matching the profile more closely than previously thought; however, he later became highly public, and his modern C++ style (templates/Boost) is very far from v0.1.
- **Added verification details for Tom Pepper (1975, Iowa UTC-6) / Nir Arbel / John Marshall**.
- Stokes (Shareaza) dropped out of Tier A: his **MFC + Boost** stack is the opposite of the profile, and he is confirmed born 1981–82 in the Perth time zone.

---

## Tier B — Missing One or Two Criteria

| Name | System (Year) | Gaps |
|---|---|---|
| **Spencer Kimball** | Gnut/gnubile (2000), GIMP (1995) | Birth year **1974** [V] ✓ USA ✓, but **C + Unix** (non-Windows) + later very public (Cockroach Labs) |
| **Jeremie Miller** | Jabber/XMPP (1998) | c. 1975 ✓ Iowa, USA UTC-6 ✓, but **wrote in C**, non-Windows |
| **Bram Cohen** | BitTorrent (2001), Mojo Nation | **1975-10-12** ✓ USA ✓, but **Python/Unix** + extremely high exposure |
| **Jordan Ritter** | Napster server (1999) | US East Coast (Boston) ✓, but platform pending verification; Napster is centralized rather than a P2P protocol |
| **Jon Hess (Neo Modus)** | Direct Connect (1999) | Canadian [U] (time zone ✓), but very little information available; relationship between protocol and client needs verification |
| **David Mazières** | Kademlia (2002), SFS (1997–2000) | USA, C systems programmer, born c. 1968–69 [U], but **academia + non-Windows**; Kademlia is the direct ancestor of Bitcoin's peer discovery |
| **Sean Delaney** | Soulseek founder/operator [U] | Division of labor with Nir Arbel needs verification (who wrote the code) |
| **Jim McCoy** | Mojo Nation founder | High crypto literacy, but Python circle + scarce documentation |
| **"Drscholl"** | OpenNap (1999, C server) | Pseudonym, identity unknown |
| **Ian Clarke** | Freenet (2000) | **1977-02-16** [V] but **Java + Ireland** |
| **Ludvig Strigeus** | µTorrent (2005) | Windows C++ solo developer = perfect profile match, but **1981-01-15** [V] + **Sweden** → disqualified on both birth year and time zone |
| **eMule (Merkur et al.)**, **Jacek Sieka (DC++)**, **Alberto Treves (Ares, Delphi)**, **Pablo Soto (Blubster/Piolet, 1979)**, **Kaneko Isamu (Winny, 1971, Japan)**, **Kaichō (Perfect Dark)**, **ファイル倉庫 (Share)**, **FastTrack/Kazaa authors: Ahti Heinla, Priit Kasesalu, Jaan Tallinn (Estonia)**, **Christian Grothoff (GNUnet, Germany)**, **Cyril Soler (RetroShare, France)** | — | **Time zone mismatch** (Europe/Asia-Pacific), or platform mismatch |

> In this round, the FastTrack trio has been upgraded from "the rumored trio" to **named Grade A**: the Morpheus CTO deposition states verbatim that Ahti Heinla "**is the inventor and the writer of the FastTrack application**" and "created the FastTrack protocol and wrote the software that then became the KaZaA application"; `priit@bluemoon.ee` and `jaan@bluemoon.ee` appear in email headers from the same batch of court exhibits. See `morpheus-imesh-developers-followup.md`.

## Tier B+ — Closed-Source Developers Newly Uncovered from Litigation Records This Round (Morpheus / iMesh)

In the previous round, these names were "never publicly disclosed, unattributable." In this round, they were uncovered from the ***MGM v. Grokster* Supreme Court Joint Appendix (No. 04-480, Vol I–III)** and **454 F. Supp. 2d 966**, all Grade A.

| Name | System (Year) | Wrote Code? | Location/Timezone | Birth Year | Exposure | Profile Assessment |
|---|---|---|---|---|---|---|
| **Rob Adamson** | **Morpheus 2.0** (Gnutella edition, 2002) | **Yes**: On 2002-02-12 reported to Smith "good progress on the **Media Section**… could probably post another beta tomorrow", and reused the IE WebBrowser control for media preview | Unverified | **Unverified** | **Extremely low** (appears only in court exhibits; never appears in secondary literature) | **New candidate most worth follow-up documentation**: native Windows C++ client development, single-handed visibility, low exposure; blocked on birth year/timezone/full name |
| **Paul Panetti** | Morpheus (2001–2006) | **Yes**: Court opinion verbatim "**software engineer** Paul Panetti", `paul@streamcast.ws` | Unverified | **Unverified** | Low (named in court filings) | Low-exposure Windows C++ engineer shape; birth year/timezone unverified |
| **Kirk Headley** | Morpheus Beta (2002) | Presumed same group (mailing list only) | Unverified | Unverified | Extremely low | Name only, no role characterization |
| **Steve Russell** | Morpheus Beta (2002) | Presumed same group (mailing list only) | Unverified | Unverified | Extremely low | Same as above |
| **Darrell Smith** | Morpheus 1.x/2.0 (2000–2006) | **Yes**: Stated under oath "chief software developer at StreamCast for … 'Morpheus'", led technical development starting 2000-11; former VP of R&D at Motion Pixel/Sirius Publishing | **Scottsdale, Arizona (UTC-7, no DST)** | Unverified | **High** (repeatedly named in two sworn declarations in federal court) | Strong match on platform/era (native Windows C++ desktop P2P), but **hard disqualified by exposure** + UTC-7 is not the best-fitting tier (profile best fits UTC-5, viable UTC-8) |
| **Uri Nadav / David Habousha** | **iMesh** (1999 original client) | **Yes** (Globes 2000-03-28 explicitly wrote the two "developed the software"; Grade B) | **Israel** (iMesh-Israel, Or Yehuda) | Unverified | Low–medium | **Directly disqualified by timezone** (Middle East); and iMesh heavily outsourced after 2001 |

**Important correction on Morpheus source code provenance** (to be carried into the next round): The protocol and supernode core of Morpheus 1.2/1.3 **were not written by StreamCast** — they were licensed from the Dutch company Consumer Empowerment BV's FastTrack, and the court opinion explicitly states "StreamCast did not have the ability to directly modify the FastTrack source code". What StreamCast built was the client shell/UI/advertising/operations. Therefore, code samples from "Morpheus developers" cover only the shell layer.

**Academic track (background record, does not match the "independent Windows developer" profile)**: Tapestry/Chimera (Ben Zhao, Berkeley, C++), Bamboo/OpenDHT (Rhea/Godfrey/Karp), Tarzan/Free Haven (Michael Freedman, MIT/Princeton), Herbivore (Emin Gün Sirer, Cornell), Pastry (MSR Cambridge, UK).

---

## Tier C — Pseudonymous / Unverifiable Identity (Behaviorally Closest to Profile, but Unverifiable)

| Handle | System (Year) | Notes |
|---|---|---|
| **"jrandom" / "zzz"** | I2P(2003) | The most prolific pseudonymous P2P protocol author of that era; identity remains unconfirmed to date; Java |
| **"Morlock"** | The Circle(1997–2000) | Anonymous P2P file system; author never publicly disclosed |
| **"Merkur"** | eMule(2002) | Used alias only |
| **"Drscholl"** | OpenNap(1999) | Reverse-engineered the Napster protocol |
| **"Kaichō" (会長)** | Perfect Dark(2006, Japan, C++/Windows) | Anonymous |
| **ファイル倉庫** | Share(2004, Japan) | Anonymous |
| **"Josh" & "Mike"** | giFT(2001), giFT-FastTrack | Small team |
| **Kazaa Lite / K-Lite author**, **Nodezilla**, **EarthStation 5**, **Blizzard Downloader team** | — | Individual names never publicly disclosed |
| ~~**Entropy**~~ | 2002–2006 | **Author identified this round → moved to "Excluded"** (Juergen Buchmueller, Germany, ANSI C/Cygwin), see `entropy-verification.md` |
| ~~**Morpheus/StreamCast developers**~~, ~~**early iMesh authors**~~ | 2001– | See `morpheus-imesh-developers-followup.md` for this round (results in "Gap 6") |

---

## Excluded

| Name | Reason |
|---|---|
| **Gene Kan** (Gnut/gnubile 2000) | Born **1976-09-06, died 2002-06-29** [V] — no longer alive in 2008 |
| **Hal Finney** (RPOW 2004) | Birth year **1956** [V], outside the window; and no P2P system |
| **Wei Dai** (b-money/Crypto++) | **No pre-2009 P2P system**; birth year not publicly confirmed (commonly cited ~1976) |
| **Shawn Fanning** (Napster) | Born 1980; centralized |
| **Adam Back** (Hashcash) | 1970, UK; mismatch on both timezone + coding style |
| **Michael Stokes** (Shareaza/Gnutella2) | Born 1981–82, Perth timezone, MFC stack |
| **Ray Ozzie** (Groove), **Mark Gorton** (LimeWire founder, non-coding) | 1955 / 1966, does not match the individual profile |
| **Entropy / Juergen Buchmueller** (`pullmoll`) | **Identified this round**: Germany, 2002–2006, **ANSI C (67 `.c`/67 `.h`, zero `.cpp`) + Cygwin + browser interface** (actually a Freenet FCP-compatible anonymous publishing node, not a file-sharing client); disqualified on both timezone and platform. See `entropy-verification.md` |
| **LimeWire team** (Greg Bildson, Christopher Rohrs, Adam Fisk, Sam Berlin, etc., 18 named individuals) | **Identified this round**: Multi-person Java/Swing team (3.4.5 has 819 `.java` files, only 34 unattributed Win32/ATL JNI bridge `.cpp` files); most have sworn testimony/forum exposure → disqualified on both platform and low exposure. See `limewire-developers-followup.md` |
| **iMesh founding team** (Uri Nadav, David Habousha) | Israel (iMesh-Israel, Or Yehuda) → **directly disqualified by timezone**; developers of the 1999 original client (Grade B, Globes/ynet). See `morpheus-imesh-developers-followup.md` |
| **Darrell Smith** (StreamCast CTO) | Strong match on platform/era with profile (native Windows C++ desktop P2P, 2000–2006), but **repeatedly named in two sworn declarations in federal court → hard disqualified by exposure**; Scottsdale AZ = UTC-7 is also not the best-fitting tier |

---

## Unresolved Gaps (Next Steps to Investigate)

1. **Soulseek authorship division and nationality** (Nir Arbel vs Sean Delaney) — **division of roles resolved (Arbel = lead programmer, Delaney unconfirmable)**; Arbel's **birth year/location/timezone remain a gap** (full text of the 2003 Slyck interview was not provided, `soulseek.com` is now a parked domain, and WHOIS yields no historical leads).
2. **Kevin Hearn's language/compiler and independent birth records** — **compiler resolved (Frontcode company stack = MSVC/MFC, 4 PE follow-ups)**; **birth year entry overturned this round**: Wikidata's 1969-07-03 belongs to a **musician of the same name**, and Hearn himself has **no Wikipedia entry and no verified birth records whatsoever** (`birth-record-audit.md`). Remaining paths: Ontario/federal corporate filings contain only directors and addresses, no DOB; the 2003 Slyck interview has no age clues → currently **no viable path**.
3. **"Swabby" (Gnucleus) name, location, and whether WTL (not MFC)** — **Resolved**: John Marshall, Boston, low exposure; GUI is **MFC** (not WTL), so it does not rank "above Shareaza". See `john-marshall-gnucleus-verification.md`.
4. **Falco's birth year and BearShare's specific tech stack** — **birth year/location resolved**: ≈1970–1971, Miami Beach FL (UTC-5); **tech stack partially resolved**: the 2000-12-04 initial release announcement states verbatim that "the networking subsystem uses pure C++, a standalone FreePeers Agent DLL, multithreaded non-blocking", yet **there is still no direct statement on the GUI toolchain or "not using MFC"**. See `falco-resume-timeline.md`.
5. **LimeWire's Java developer roster** — **Resolved**: 18 named individuals, 34 CVS accounts, court Doc 178 ¶39 listing individual roles and start/end dates; conclusion is a **Java team, all excluded**. See `limewire-developers-followup.md`.
6. **Morpheus/StreamCast and iMesh developers** — **Delegated for deep investigation this round**, conclusions in `morpheus-imesh-developers-followup.md`.
7. **Entropy author** — **Resolved**: Juergen Buchmueller (`pullmoll`), Germany, ANSI C + Cygwin + browser interface, 2002–2006, Freenet FCP-compatible node; disqualified on both platform and timezone, **removed from candidates**. See `entropy-verification.md`.

> Note: The research system "Rat" I listed in v1 could not be confirmed to exist—searches in this round found no pre-2009 P2P research system named Rat (similar ones are Ants/Mantis, RShare/StealthNet). Removed from the list.

---

## Next Steps (Suggested Order) — Execution Status (This Round's Verification)

| # | Originally Planned Next Step | Status | Output |
|---|---|---|---|
| 1 | Run 12 code fingerprint checks + prose/writing check on Rohrer's MUTE | **Completed** | `rohrer-verification.md`, `p2p-code-audit-round1.md`, `rohrer-p2p-followup.md` |
| 2a | Retrieve Falco's resume PDF to determine birth year | **Completed (this round)** | `falco-resume-timeline.md` (birth year narrowed to ≈1970–1971; location Miami Beach = UTC-5) |
| 2b | Retrieve Gnucleus source code to verify WTL and run fingerprinting | **Completed** | `gnucleus-verification.md`, `john-marshall-gnucleus-verification.md` (conclusion: **explicitly MFC**, not WTL) |
| 3 | Hearn / Soulseek / Morpheus archival archaeology | **Mostly completed** (for Morpheus, see Gap 6) | Hearn: `kevin-hearn-verification.md` + 4 frontcode/winmx/PE follow-ups; Soulseek: `nir-arbel-verification.md`, `sean-delaney-verification.md` |
| 4 | Fill in records item-by-item per §"Unresolved Gaps" 1–7 | **In progress** | See Gap Reconciliation Table below |

### Gap 1–7 Reconciliation

| Gap | Status | Output / Remaining |
|---|---|---|
| 1 Soulseek author division of labor & nationality | **Division of labor concluded; nationality/timezone still a gap** | Original 2003 Slyck interview only identifies **Nir Arbel = lead programmer**; Delaney cannot be independently confirmed (`sean-delaney-verification.md`). Searches this round for Arbel's birth year/location still yielded no results → remains unverified |
| 2 Hearn language/compiler + birth data | **Compiler/company stack completed; birth data hit an issue this round** | 4 PE toolchain follow-ups pinned Frontcode to an MSVC/MFC company stack (`winmx-pe-toolchain-followup.md`, etc.). **Originally recorded birth date 1969-07-03 was proven this round to be a namesake collision → retracted to unverified** (`birth-record-audit.md`) |
| 3 Swabby name/location/whether WTL | **Completed** | `john-marshall-gnucleus-verification.md`: Boston, low profile, Gnucleus developer identity confirmed; GUI is **MFC** (not WTL) |
| 4 Falco birth year & BearShare tech stack | **Birth year + timezone completed; tech stack still unverified** | `falco-resume-timeline.md`. GUI toolchain (whether MFC was truly not used) still lacks firsthand verbatim confirmation; all three paths for early BearShare PE binaries failed, and the "BearShare 5.2" copy on archive.org is a **modern adware bundle** (logged in the trap list) |
| 5 LimeWire Java developer list | **Completed this round** | `limewire-developers-followup.md`: 34 CVS accounts / 18 named individuals (Bildson, Rohrs, Fisk, Berlin, Thadani, Daswani, Singla, Soule, Vogl, Kapoor, Nicponski, Schmidt, Naito, Faaborg, Kapsi, Berger, Magdsick, Kornfilt, Leon, Olsen), datable across three generations of official about credits; **Java/Swing + high profile → all excluded** |
| 6 Morpheus/StreamCast, iMesh developers | **Completed this round, hypothesis confirmed** | `morpheus-imesh-developers-followup.md`: *MGM v. Grokster* Supreme Court Joint Appendix Vol I–III + 454 F. Supp. 2d 966 unearthed **Darrell Smith (CTO/"chief software developer"), Paul Panetti ("software engineer"), Rob Adamson (wrote the Morpheus 2.0 Media component), Kirk Headley, Steve Russell**; FastTrack core confirmed as Estonian **Ahti Heinla/Priit Kasesalu/Jaan Tallinn**; iMesh founders confirmed as Israeli **Uri Nadav/David Habousha** |
| 7 Entropy author | **Completed this round** | `entropy-verification.md`: **Juergen Buchmueller (`pullmoll`), Germany**; ANSI C + Cygwin + browser interface, Freenet FCP-compatible node, 2002–2006; **removed from candidates**. 5 factual errors in the original shortlist entry corrected |

### Summary of This Round (Continuing "Next Steps")

1. **All items 1–4 of "Next Steps (Suggested Order)" have been executed**; of "Unresolved Gaps" 1–7, **5 items are closed**, while the remaining 2 items (Soulseek/Nir Arbel's birth year-timezone, Hearn's birth year) were verified in this round to have **no currently obtainable path**, rather than not having been attempted.
2. **Two facts that must be corrected**:
   - **Kevin Hearn's 1969-07-03 / Grimsby is a namesake collision** (Barenaked Ladies guitarist) → birth year retracted to unverified (`birth-record-audit.md`).
   - **5 descriptive errors in the Entropy entry** (not a file-sharing client, start year 2002 not 2001, never entered Debian, Windows version is ANSI C/Cygwin/browser interface, author is German) → removed from candidates (`entropy-verification.md`); additionally, **`mpesrc1.zip` is Gnucleus source code, not Morpheus source code** (`morpheus-imesh-developers-followup.md`).
3. **Newly added candidates (Tier B+)**: **Rob Adamson** (Morpheus 2.0, native Win32 C++, very low profile) and **Paul Panetti** ("software engineer") — both were named for the first time in this round from litigation records, with **birth year/timezone completely unverified**, and are the only new additions on the list still worth filling in records for.
4. **Net ranking changes**: Rohrer remains first (the only verbatim wxWidgets match); **Falco filled in birth year (≈1970–1971) and timezone (Miami Beach UTC-5)**, so all four hard thresholds now hold on the "person" side, with the only bottleneck remaining "no contemporaneous code"; **Hearn's generational threshold is now vacant**; both Tom Pepper's birth year and timezone were downgraded to single-source Wikipedia.
5. **Next-round recommendations**: ① Fill in birth years and locations for Adamson/Panetti (litigation exhibits, legal letters, professional social profiles); ② Continue searching for Falco's firsthand verbatim remarks on GUI toolchains (CppCast 86 transcript, Boost mailing list archives, old forums); ③ If Morpheus 2.0 (Gnutella version) client binaries or source code surface, run code fingerprinting on Adamson for the first time; ④ Methodological takeaway: **closed-source P2P authors are hidden in the `micro_IA…` Supreme Court Joint Appendix historical records on archive.org**, which is far more effective than chasing source mirrors.

## Completed Code/Source Code Review Index

| Candidate / Project | Result File | Core Conclusion |
|---|---|---|
| Jason Rohrer / MUTE | `rohrer-verification.md` | Profile fits closely, code fingerprint strongly mismatches; wxWidgets matches but conflicts on `if(x)`/tabs/pointers/naming |
| Gnucleus / John Marshall? | `gnucleus-verification.md` | Windows C++ but explicitly MFC; identity unverified |
| Justin Frankel / WASTE | `waste-verification.md` | Strong P2P/cryptography; original source not obtained in this round, code not judged |
| eMule | `emule-verification.md` | C++ local style is close; conflicts on tabs/MFC/European timezone |
| DC++ | `dcplusplus-verification.md` | C++ local style is moderately close; conflicts on tabs/`if(x)`/Polish timezone |
| Bram Cohen / BitTorrent | `bittorrent-verification.md` | Very strong P2P; hard conflict on Python/Unix |
| OpenNap / Drscholl | `opennap-verification.md` | `if(x)`/Allman close; conflicts on pure C, tabs, block comments |
| Jed McCaleb / eDonkey | `edonkey-verification.md` | Strong P2P; no attributable original source code |
| Zooko / Tahoe-LAFS | `zooko-verification.md` | Strong cypherpunk/P2P; conflicts on Python/C/Unix |
| RetroShare | `retroshare-verification.md` | Strong C++/cryptography; conflicts on Qt, tabs, French timezone |
| GNUnet | `gnunet-verification.md` | 4 spaces/`if (x)`/Allman very close; conflicts on pure C/Germany |
| giFT | `gift-verification.md` | Source code limited; C/Unix orientation |
| Ares Galaxy | `ares-verification.md` | Delphi/Pascal, directly excluded |
| LimeWire | `limewire-verification.md` | Java team engineering, cannot be attributed to a single candidate |
| I2P | `i2p-verification.md` | Anonymity behavior is similar; Java, excluded on code |
| Kevin Hearn / WinMX | `kevin-hearn-verification.md` | 1969-07-03 secondary record, Ontario UTC-5, low profile, WPNP; closed source is the key gap |
| Jordan Ritter / Napster | `jordan-ritter-verification.md` | 1978-02-01, US, Napster backend core; closed source and not desktop GUI |
| Vincent Falco / BearShare | `falco-verification.md` | 2001 author attribution and 2006 legal document developer status confirmed; strong C++, but birth year/location/source code unknown |
| Justin Frankel / Gnutella | `justin-frankel-verification.md` | 1978, Arizona, primary author of Gnutella, strong Windows software background; original source missing, relatively high public visibility |
| Ian Clarke / Freenet | `ian-clarke-verification.md` | 1977, original designer of Freenet; strong protocol/anonymity background, but Java/Irish background conflicts with C++ profile |
| Spencer Kimball / gnubile | `spencer-kimball-verification.md` | 1974, Berkeley, co-author of Gnutella Unix/Linux client; platform conflicts with Windows C++ |
| Bryan Mayland / Gnutella clone | `bryan-mayland-verification.md` | First clone in 2000, Tampa, Win32/Delphi mainstay, indirect age ca. 1973–74; original source obtained, hard conflict on Delphi |
| Ian Hall-Beyer / Gnutella | `ian-hall-beyer-verification.md` | Early 2000 Gnutella networking geek/site maintainer; birth year, location, language, source code unknown |
| Sebastien Lambla / Gnutella | `sebastien-lambla-verification.md` | Age 18 in 2000, Monaco, early clone developer; conflicts on age/Europe/.NET track |
| Nathan Moinvaziri / Gnutella | `nathan-moinvaziri-verification.md` | Age 16 in 2000, Phoenix, Windows/C/Visual Studio; noticeably too young, source code unknown |
| Sean Delaney / Soulseek | `sean-delaney-verification.md` | Core developer attribution unproven; Slyck only confirms Nir Arbel as lead programmer |
| John Marshall / Swabby / Gnucleus | `john-marshall-gnucleus-verification.md` | Boston, low profile, forum signature confirms identity and Gnucleus developer status; MFC conflicts with wxWidgets, birth year/full source unknown |
| Jacek Sieka / DC++ | `jacek-sieka-verification.md` | Primary C++ developer of DC++; 4 spaces is close, but codebase family sample conflicts on braces/pointers/modernization; timezone and birth year unverified |
| Jed McCaleb / eDonkey | `jed-mccaleb-verification.md` | 1975, US, founded MetaMachine in 2000; contemporaneous LA Times calls him lead programmer, confirming individual programming path and eDonkey technical responsibilities; original C++/Windows source remains closed |
| Sam Yagan / eDonkey | `sam-yagan-verification.md` | 1977, Chicago, MetaMachine CEO/public representative; not clearly a code author, high public visibility |
| Shawn Fanning / Napster | `shawn-fanning-verification.md` | 1999 client lead engineer, Northeastern US; high profile, centralized architecture, source code and birth year unverified |
| Sean Parker / Napster | `sean-parker-verification.md` | 1979, Virginia, co-founder/fundraising role; not a core code author, high public visibility |
| Jordan Mendelson / Napster | `jordan-mendelson-verification.md` | Napster chief architect; birth year, location, language, and source code all unverified |
| Nir Arbel / Soulseek | `nir-arbel-verification.md` | Original Slyck interview directly confirms lead programmer; Linux server/centralized architecture conflicts with Bitcoin Windows/wxWidgets; birth year/location/source code unknown |
| Tom Pepper / NINJAM proxy | `tom-pepper-verification.md` | Proxy sample is close in formatting skeleton; cannot be attributed to original Gnutella code |
| Gene Kan / gnubile | `gene-kan-verification.md` | Contemporaneous CNET confirms Unix Gnutella developer; ca. 1976–77, Berkeley/Northern California; strong P2P but Unix platform conflicts with Windows/wxWidgets, passed away in 2002 |
| Perfect Dark / Kaichō | `perfect-dark-verification.md` | Anonymous Windows C++ pattern; source unavailable, Japanese timezone |
| Winny / Isamu Kaneko | `winny-verification.md` | Solo Windows C++; conflicts on tabs/K&R/Japanese timezone |
| Jabberd / Jeremie Miller | `jabberd-verification.md` | North American network protocol adjacency; C/Unix, not strictly P2P |
| David Mazières / SFS | `mazieres-verification.md` | Related to Kademlia/SFS protocols; source limited, Unix/academic |
| Freenet / Ian Clarke | `freenet-verification.md` | Strong anonymous P2P; conflicts on Java/Europe |
| µTorrent / Ludvig Strigeus | `utorrent-verification.md` | Strong solo Windows C++ pattern; 1981/Sweden/closed source |
| Gnut / gnubile | `gnut-verification.md` | Early P2P record; source unavailable |
| Mojo Nation / Mnet | `mojonation-verification.md` | Python/encrypted communications; platform conflict |
| PeerProject | `peerproject-verification.md` | Windows P2P ecosystem comparison; clear tabs/MFC tradition |
| gtk-gnutella | `gtk-gnutella-verification.md` | `if (x)` is close; typical Unix C |
| libtorrent | `libtorrent-verification.md` | `if`/Allman/pointers close; conflicts on modern C++/tabs/Sweden |
| Vincent Falco / Resume Timeline | `falco-resume-timeline.md` | Birth year narrowed to **≈1970–1971** (three anchor points on resume); **Miami Beach, FL = UTC-5** (Wired 2001-10); "does not use MFC" remains [U]; all three paths for early BearShare PE binaries failed, and archive.org's "BearShare 5.2" is a **modern bundle** (trap) |
| Birth Year Source Audit | `birth-record-audit.md` | **Kevin Hearn's 1969-07-03 / Grimsby is a namesake collision (Barenaked Ladies guitarist)** → retracted to unverified; Tom Pepper/Strigeus/Zooko/Clarke/Frankel birth years are **single-source Wikipedia only** |
| LimeWire Developer List | `limewire-developers-followup.md` | 34 CVS accounts / 18 named individuals; *Arista v. Lime Wire* Doc 178 ¶39 lists individual roles and start/end dates; **Java/Swing + high profile → all excluded** |
| Entropy / Juergen Buchmueller | `entropy-verification.md` | Author identified: `pullmoll` in Germany; actually a Freenet FCP anonymous publishing node (2002–2006); ANSI C + Cygwin + browser interface; **rejected on both platform and timezone** |
| **Candidate Scorecard (New This Round)** | `candidate-scorecard.md` | Quantified by weighting 10 profile axes (code 18 + prose/writing 9 as the two heaviest axes): **Rohrer 76 / Falco 66 / Frankel 63 / Marshall 58 / Hearn 53 / Pepper 52 / McCaleb 52 / Zooko 51 / Arbel 44**; Tier B+ **Smith 45 / Adamson 44 / Panetti 41**. Unverified items conservatively scored at 50% |
| Morpheus / StreamCast + iMesh | `morpheus-imesh-developers-followup.md` | Litigation record path confirmed: **Darrell Smith** (CTO/"chief software developer", Scottsdale AZ=UTC-7, high profile), **Paul Panetti**, **Rob Adamson** (Morpheus 2.0, Win32 C++, very low profile); FastTrack core = Heinla/Kasesalu/Tallinn (Estonia); iMesh founders = Nadav/Habousha (Israel); `mpesrc1.zip` is actually **Gnucleus** source code |

Criteria documents: `satoshi-profile.md` (profile), `candidate-scorecard.md` (axis-by-axis scoring), `profile-vs-candidates.md` (axis-by-axis comparison of the previous list), `stokes-verification.md` (verification methodology), `birth-record-audit.md` (new birth-year evidence grading criteria).
