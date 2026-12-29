# Kevin Hearn / WinMX Verification

## Important Updates

Birth year lead for Kevin Hearn: Wikidata item [Q3492567](https://www.wikidata.org/wiki/Q3492567) currently records **1969-07-03**, with birthplace pointing to **Grimsby, Ontario, Canada**. The birth date source is only Wikipedia (not an independent primary biography), so it remains marked as "secondary / pending independent verification"; Ontario is in UTC-5.

## WinMX Information

[WinMX information](https://en.m.wikipedia.org/wiki/WinMX) explicitly states that WinMX is a P2P file-sharing program written in 2000 by Kevin Hearn (President of Frontcode Technologies) in Windsor, Ontario; released on 2000-12-04. WPNP (WinMX Peer Network Protocol) began being used starting with WinMX 2 (May 2001).

## Acquisition of Original Slyck Interview Archive

Previously only Numerama paraphrases were available; in this round, the original Slyck page [WinMX - Powerhouse P2P](https://web.archive.org/web/20030618192112/http://www.slyck.com/news.php?story=165) was obtained, dated **2003-05-30**, authored by Thomas Mennecke. The page explicitly introduces the interviewee as Frontcode President Kevin Hearn. The answers in the page's Q&A are labeled `WinMX:`, which, combined with the title, introduction, and Frontcode president title, constitutes a direct response archive of Hearn/Frontcode rather than Numerama's secondary summary.

Direct technical statements from Hearn/Frontcode include:

- “Currently we are in the middle of a FULL re-write of the entire WinMX code base.”
- v4.0 will be completely redesigned;
- After v3.31, development continued on v3.4, approaching beta testing;
- Later decided to scrap the entire v3 core and start fresh;
- New source management uses an intelligent algorithm considering dynamic factors such as connection speed, download speed, and queue positions;
- persistent WPN entries and user search;
- Library updates silently in a separate background thread;
- URL linking support was already “written and thoroughly tested”;
- Regarding WPN population size, Hearn explicitly stated that there was not enough data to provide meaningful population estimates.

The value of this material is that it directly confirms Hearn/Frontcode made first-hand statements regarding engineering decisions and implementation status on "rewriting the entire codebase, discarding the old core, redesigning source management, background threads, link support, and network statistics." It still cannot prove that Hearn wrote all the code alone, but it is far stronger than news paraphrases.

## Public Writing and Satoshi Fingerprinting

The original responses clearly consist of short sentences, technical feature lists, and cautious hedging: for example, “I can't speculate on a completion date yet” and “I don't have enough data available ...”. However, the interview page may have been edited, and the answers are uniformly labeled `WinMX` rather than an individual's name; the sample length is also very short. Therefore, double-spacing, sentence length, spelling, or `it's`/`it is` cannot be reliably compared, and it can only be recorded as "technically compatible expression style, but non-quantifiable."

## Code Evidence

WinMX is proprietary software, and the original source code has not been obtained; C++ as the language/compiler of the main client still cannot be treated as a proven fact.

Wayback successfully retrieved Frontcode's `QuickClose.exe`: PE32, Intel 80386, timestamp **2000-06-14 20:03:36 UTC**, importing `MFC42.DLL`, `MSVCRT.dll`, and `__CxxFrameHandler`. This proves that at least one Frontcode tool from 2000 used the MSVC/MFC C++ tech stack, but the tool contains no author string, cannot be directly attributed to Kevin Hearn, and is not the WinMX main client.

Additionally, Frontcode's `mcrypt10bexp.exe` (MessageCrypt v1.0 beta) self-extracting installer was obtained. The internal `DATA.TAG` specifies `Company=Frontcode Technologies`, `readme.txt` specifies `Copyright (C) 2000 Frontcode Technologies`, and it requires `mfc42.dll` and `msvcrt.dll`. The product involves proprietary QuickScram, a Blowfish plugin, keysets, and algorithm plugins, demonstrating that Frontcode indeed had Windows encryption software and a C++/MFC product line in 2000; however, without Kevin Hearn's personal attribution, the coding style or cryptographic implementation cannot be directly attributed to him. See `frontcode-messagecrypt-followup.md` for details.

In this round, binary snapshots were also retrieved from Wayback for the official WinMX domain: `winmx250.exe` (2001-05-17, PE32, 1,672,192 bytes, PE timestamp 2001-01-09), `winmx260.exe` (2001-10-25, PE32, 1,681,408 bytes, same PE timestamp), and `serverless.exe` (2001-04-16, PE32, 69,632 bytes, PE timestamp 2001-04-04). The latter directly imports `MFC42.DLL`, `MSVCRT.dll`, and `WSOCK32.dll`, and contains strings for incoming/remote connection, host cache, port listening, and IP filtering; VERSIONINFO also states `Serverless MFC Application`, `InternalName=Serverless`, `ProductName=Serverless Application`, `ProductVersion=1, 0, 0, 1`, and `Copyright 2001 Frontcode Technologies`. Binary strings also include configuration/status text such as UDP socket, transfer request, command/client/remote connection, peer cache, IP/password filtering, and shared file list sending. Both main client files contain `AppName=WinMX`, but have no direct MFC42/MSVCRT imports. This confirms physical Windows x86/networking component artifacts of the WinMX product line, but without Hearn's personal attribution, they cannot serve as a personal code fingerprint. See `winmx-early-binary-followup.md` for details.

Inside the WinMX 2.5/2.6 installers, `DATA.TAG` respectively specifies Frontcode Technologies, WinMX, Version 2.5/2.6, and Category Internet Tool. Version 2.6's `license.txt` directly states that the peer cache does not index files, only reflects user IPs to facilitate direct connections, and stipulates that the laws of the Province of Ontario apply. This is contemporaneous company product/legal copy rather than Hearn's personal writing, but it provides physical evidence for the peer-cache architecture and Ontario provenance. Inside the InstallShield CAB, file deployment references to `WinMX.exe` and MFC42/MSVCRT/MSVCIRT are also visible, though the actual main client PE cannot currently be reliably extracted; it was determined to be an InstallShield 6 `ISc(` proprietary container, and an attempt to manually compile unshield failed because the current environment lacks cmake/OpenSSL headers and configuration remained incomplete. The outer wrapper linker cannot be treated as the WinMX main program fingerprint. See `winmx-installer-license-followup.md` for details.

Frontcode's `combine.exe` was also retrieved (2001 snapshot, PE timestamp 2000-04-15, MFC42/MSVCRT, `CompanyName=Frontcode Technologies`, 2000 copyright). It is a non-P2P word-combination GUI tool, yet it shares the MFC/version resource template with Serverless; this indicates that MFC was a company-level Frontcode tech stack and cannot be directly attributed to Hearn's personal style. See `frontcode-binary-crosscheck.md` for details.

PE toolchain cross-checking shows that `winmx250/260.exe` are WinZip/InstallShield wrappers with a 5.10 linker and cannot be treated as main client compiler fingerprints; `serverless.exe` is a standalone network component with a 6.0 linker and MFC42/MSVCRT/WSOCK32; `combine.exe` is a non-P2P GUI with a 5.10 linker and MFC42/MSVCRT. All targets are Windows GUI/Windows 4.0. Without PDBs or source code, attribution to Hearn cannot be made from the linker. See `winmx-pe-toolchain-followup.md` for details.

The supplementary [Frontcode Contact page](https://web.archive.org/web/20010501161711/http://www.frontcode.com/contact/) (2001-05-01) lists WinMX Technical Support, Other Technical Support, and Custom Programming Inquiries at `custom@frontcode.com`, but contains no individual names or roster of programmers. The ClipGrab/MessageCrypt product pages also lack author attribution; they only prove Frontcode's portfolio of Windows desktop, network communications, and encryption products, and cannot directly prove Hearn's personal code.

Other support archives show that in 2001 Frontcode provided email support via `support@frontcode.com`, and in 2004 discontinued email support due to millions of WinMX users, shifting to online help and newsgroups. These are company policies, not Hearn's personal writing; personal writing samples cannot be constructed from them. See `frontcode-support-pages.md` for details.

## Subsequent Project Continuity: Tixati/Fopnu

[Tixati information](https://en.wikipedia.org/wiki/Tixati) records that Tixati was released on **2009-06-27** as a proprietary **C++** P2P client supporting Windows and Linux. Official Canadian corporate records for [Tixati Software Inc.](https://ised-isde.canada.ca/cc/lgcy/fdrlCrpDtls.html?corpId=7198051) further directly list **Kevin Hearn as director and controlling shareholder with over 75% of shares**, with the company incorporated on 2009-06-28 and registered in Toronto, Ontario. This fills in evidence of post-WinMX project continuity.

However, corporate director/controlling-shareholder records are still not proof of source code authorship; without obtaining Tixati's source code, its C++ coding style cannot be backfilled onto WinMX. On the Tixati forum, a user claimed they later discovered Tixati was written by “THE SAME GUY”, but this is merely a community user statement without an officially confirmed name and cannot substitute for corporate records or source code. See `tixati-kevin-hearn-continuity.md` for details.

## Profile Comparison

| Axis | Result |
|---|---|
| P2P experience | Strong: WinMX/WPNP, from 2000 |
| Birth year | 1969-07-03, secondary source, pending independent verification |
| Location/Timezone | Ontario (Grimsby/Windsor), UTC-5, matches |
| Windows desktop | Strong, WinMX is a Windows client |
| C++/wxWidgets/Win32 | Frontcode tools prove MSVC/MFC presence; WinMX main client language remains unverified independently |
| Low public exposure | **Very strong** |
| Writing fingerprint | 2003 original interview exists, but sample is short and constrained by editing and attribution format; cannot be quantified |
| Source code | Closed-source |

## Current Rating

Hearn remains one of the highest-priority candidates to investigate at the profile level: eastern North America, born in 1969, low public exposure, and a complete P2P network project around 2000. The original Slyck interview further strengthens evidence of his architecture/rewrite experience and cautious technical expression; physical Frontcode tools reinforce evidence of a Windows C++ environment. However, because main client source code attributable to Hearn cannot be obtained, the code axis still cannot be determined.
