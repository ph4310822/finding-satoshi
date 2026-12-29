# P2P Code/Archive Audit Round 1

## Methodology and Limitations

This round uniformly documents personal identity, P2P project/protocol experience, source code provenance, language/platform, time zone, and Bitcoin v0.1 code style matching. Modern successor code cannot automatically represent early authors; team code cannot be attributed to an individual; closed-source projects record only the project-level tech stack and must not fabricate personal code statistics.

## Candidates and Key Conclusions

1. **Kevin Hearn / WinMX**: Evidence for age, Ontario/UTC-5, low profile, WPNP/supernode/host-cache, 2003 original interview, Frontcode C++/MFC, and the MessageCrypt cryptographic tool is the most complete. Main WinMX/Tixati source code is missing.
2. **Jed McCaleb / eDonkey**: 1975, United States; contemporaneous LA Times article calls him MetaMachine lead programmer; personal trajectory from Apple Macintosh shareware → eDonkey is clear. Original C++/Windows source code is closed-source.
3. **Vincent Falco / BearShare**: Strong authorship evidence; 2001 BearShare Windows/Gnutella product records; original source code/PE missing.
4. **Tom Pepper / Gnutella**: Contemporaneously confirmed by CNET, Washington Post, and Wired as co-author / Nullsoft project lead; source code missing, and NINJAM cannot be attributed to an individual.
5. **John Marshall / Gnucleus**: Boston, low profile, historical attributed GnucDNA source code obtained; copyright directly states `John Marshall Group` and `swabby@c0re.net`. 162 files / ~46,260 lines: tabs 86.8%, `if(x)` 81.8%, Allman 52.3%, type-side pointers 64.6%, C-prefixed classes 61, `NULL` 582, `bool fFoo` 0; conflicts with Bitcoin v0.1's 4-space / `if (x)` / f-prefix.
6. **Jordan Ritter / Napster**: Backend, centralized services, database, and load-balancing core; does not match a Windows GUI author profile.
7. **Nir Arbel / Soulseek**: Original Slyck interview confirms lead programmer; Linux server / centralized architecture, source code missing.
8. **Gene Kan / Gnutella clone**: Unix version developer, Berkeley / Northern California; platform conflict and source code missing.
9. **Bryan Mayland**: 2000 Gnutella v0.48 Delphi clone, directly attributed in source code; Pascal conflict.

## Subsequent Additions in This Round

- Frontcode MessageCrypt: Two 2000 Wayback snapshots yielded the same 1,001,472-byte installer; internal file date is 2000-06-14, `DATA.TAG` states Frontcode Technologies, depends on MFC42/MSVCRT, and contains QuickScram/MessageCrypt installation contents. Standalone Blowfish/QuickScram files were not obtained. No personal attribution to Hearn.
- Frontcode contact/product pages: The 2001 Contact page lists WinMX Technical Support, Other Technical Support, and Custom Programming Inquiries at `custom@frontcode.com`; the ClipGrab/MessageCrypt pages confirm Windows 95/98 desktop tools, clipboard/IP/point-to-point usage, and Blowfish/keyset/plugins. No personal names appear, so they cannot be attributed to Hearn.
- Frontcode support page: In 2001, `support@frontcode.com` provided email support; in 2004, email support was discontinued due to millions of users, shifting to online help and newsgroups; the page is company policy, has no personal signature from Hearn, and cannot serve as a writing fingerprint.
- Early WinMX PEs: Obtained `winmx250.exe` (2001-05-17, PE32, 1,672,192 bytes), `winmx260.exe` (2001-10-25, PE32, 1,681,408 bytes), and `serverless.exe` (2001-04-16, PE32, 69,632 bytes) from Wayback snapshots of the official domain. Both main clients contain `AppName=WinMX`; `serverless.exe` directly imports MFC42/MSVCRT/WSOCK32 and contains strings for UDP socket, transfer request, incoming/remote/command/client connection, host cache, port listening, IP/password filtering, and shared file list; VERSIONINFO specifies `Serverless MFC Application`, `InternalName=Serverless`, `ProductName=Serverless Application`, `ProductVersion=1, 0, 0, 1`, and Frontcode 2001 copyright. This is a product-level Windows/networking artifact and does not provide personal provenance or a code fingerprint for Hearn.
- Frontcode binary cross-sample: Obtained `combine.exe` (2001-08-07 snapshot, PE timestamp 2000-04-15, 14,848 bytes); directly imports MFC42/MSVCRT/KERNEL32/USER32/SHELL32, and its resources specify `CompanyName=Frontcode Technologies`, `Combine Application`, and 2000 copyright. Combine is a non-P2P word-combining GUI utility that shares the MFC/version-resource template with Serverless, indicating MFC is a company-wide commonality and cannot be directly attributed to Hearn individually.
- WinMX license/installer metadata: 2.5/2.6 `DATA.TAG` directly states Frontcode Technologies, WinMX, version numbers, and Internet Tool; 2.6 `license.txt` explains that the peer cache does not index files, merely reflects user IPs to facilitate direct connection, and is governed by Ontario law. This is contemporaneous company-level architectural copy, not Hearn's personal prose or source code.
- WinMX PE toolchain cross-check: `winmx250/260.exe` are WinZip/InstallShield wrappers built with the 5.10 linker; `serverless.exe` is a standalone networking component built with the 6.0 linker using MFC42/MSVCRT/WSOCK32; `combine.exe` is a non-P2P GUI built with the 5.10 linker using MFC42/MSVCRT. All target Windows GUI / Windows 4.0; without PDBs/source code, neither the linker nor the import table can be attributed as Hearn's personal fingerprint.
- WinMX CAB extraction: Inside the outer package is an InstallShield `ISc(` container rather than a standard Microsoft CAB; deployment metadata for `WinMX.exe`, Mfc42.dll, MSVCRT.DLL, and MSVCIRT.DLL is visible, but the actual main client PE could not be extracted. An attempt to manually compile `unshield` failed because the current environment lacks cmake, OpenSSL headers, and complete configuration macros; the failed attempt was not treated as extraction evidence. Therefore, the wrapper linker must not be treated as the fingerprint of the main WinMX executable.
- BearShare/Falco secondary search: Re-checked historical records and multiple download paths for `BEAR222.EXE`; records confirm 2001-04-16, ~1.2 MB, Windows 95/98/NT/2000, and Free Peers/Gnutella, but all current paths return 404 or no file, so PE/source code remains unavailable.
- Tixati continuity: Official Canadian corporate records list Kevin Hearn as director and controlling shareholder (>75% shares) of Tixati Software Inc., incorporated on 2009-06-28 with a registered address in Toronto. Tixati is publicly described as a Windows/Linux C++ P2P client. Early Tixati PEs were not obtained in this round and cannot be used for Hearn's personal code fingerprint. Forum users claim Tixati was written by the "same person" behind WinMX, but this is only community corroboration without official name confirmation.
- Tom Pepper background audit: Wikipedia wikitext shows the sole reference for 1975-08-24 / Des Moines is Andrew Oram's 2001 O’Reilly P2P book; some career details are marked citation needed. Birthdate / UTC-6 should not be rated as high confidence.
- Gnutella provenance: Wired reported on 2000-03-15 that AOL characterized Gnutella as an unauthorized freelance project and pulled the download site, and Slashdot coverage led to the beta's shutdown; the planned closed beta and 1.0 release had no public source-code follow-up. An Arquivo.pt snapshot of Slashdot from 2000-03-14 further specifies that it was then version 0.48, Windows-only, with source "not currently available", and planned to release source code and clients for other OSes only at v1; the original code remains unavailable.

## Code Metrics Summary

- Satoshi v0.1: 4-space, `if (x)`, K&R, `//`, C-prefixed classes, `bool fFoo`, `NULL`, wxWidgets/Win32.
- GnucDNA/John Marshall: tabs 86.8%, `if(x)` 81.8%, Allman 52.3%, type-side pointers 64.6%, C-prefixed classes 61, `bool fFoo` 0.
- Falco Boost.Beast: 4-space 100%, `if(x)` 67.5%, Allman 58.8%, type-side pointers 46.5%, C-prefixed classes 0.
- Falco NuDB: 4-space 100%, `if(x)` 87%, Allman 59%, type-side pointers 95.1%, C-prefixed classes 0.
- Tom Pepper/Frankel NINJAM/WDL proxy: Locally close in formatting, but non-contemporaneous and cannot be attributed to Pepper.

## Interim Assessment

Hearn has the strongest profile continuity, but lacks personal source code; McCaleb has the strongest contemporaneous lead-programmer evidence, but the source code is closed-source; Falco's authorship is clear, but original source code is missing; Pepper's co-authorship is clear, but his individual code is unknown. No candidate simultaneously satisfies all five criteria: "identity, contemporaneous personal source code, platform, time zone, and code fingerprint."
