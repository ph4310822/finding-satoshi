# Frontcode MessageCrypt Artifact Archive

## Acquired Files

Wayback successfully retrieved `mcrypt10b.exe` / `mcrypt10bexp.exe`, the WinZip self-extracting installer for Frontcode MessageCrypt v1.0 beta:

- File size: 1,001,472 bytes;
- PE32 Intel 80386 Windows self-extracting executable;
- Outer self-extractor PE timestamp: 1997-07-16 (this is the legacy build timestamp of the WinZip self-extractor and must not be treated as the MessageCrypt release date);
- Internal archive file timestamps cluster around **2000-06-14**;
- `DATA.TAG` explicitly states `Company=Frontcode Technologies` and `Application=MessageCrypt`;
- Contains `MessageCrypt.exe`, `QuickScram.exe`, installation help, licensing, and configuration files.

In this round, the same package was retrieved again from another 2000-08-21 snapshot, confirming that the file is stably preserved; `mcrypt10b.exe` and `mcrypt10bexp.exe` are the identical 1,001,472-byte installer in the current archive. Standalone download paths for `Blowfish.exe` and `QuickScram.exe` were not obtained, returning 404 and 429, respectively.

## Direct Textual Evidence

The internal `readme.txt` states:

```text
MessageCrypt version 1.0 beta
Copyright (C) 2000 Frontcode Technologies
```

It also explicitly specifies:

- Target systems are Windows 95/OSR2 and Windows 98/98SE; NT is untested;
- Requires `mfc42.dll` and `msvcrt.dll`;
- Uses the proprietary QuickScram algorithm;
- U.S./Canadian users can download the Blowfish plugin;
- Algorithm plugins were planned to be distributed via `mcalgos.html`;
- Bug report/support addresses use `@frontcode.com`;
- The default installation directory is `C:\Program Files\MessageCrypt\`.

The previously retrieved product page also notes that MessageCrypt uses Blowfish and converts text from base-94 to base-256, encrypts it, and then converts it to base-91 for transmission; the planned one-time-pad plugin is described as "virtually unbreakable" when properly implemented.

## Significance for Kevin Hearn

This is not the main WinMX client, nor does it carry an individual byline, so the MessageCrypt code cannot be directly attributed to Hearn. However, it is a physical artifact carrying Frontcode corporate provenance, internal file timestamps from 2000, MSVC/MFC dependencies, and technical documentation of a cryptographic product:

- Frontcode did indeed develop native Windows encryption software in 2000;
- The company's tech stack explicitly included MFC42/MSVCRT;
- The team had hands-on product experience with Blowfish, pluggable algorithms, character encoding, and keysets;
- This is consistent with Hearn serving as Frontcode President and lead WinMX architect, though still insufficient to prove that Hearn personally wrote MessageCrypt.

## Comparison with the Bitcoin Profile

- Era: 2000, match;
- Platform: Windows 95/98/NT, match;
- Language/toolchain: MFC42/MSVCRT, strongly suggesting Visual C++, though `MessageCrypt.exe` has not yet been extracted individually from the InstallShield CAB;
- Cryptography: Blowfish, QuickScram, keysets, pluggable algorithms; team capabilities match;
- Individual code: unattributable; indentation, bracing, or naming conventions cannot be measured;
- Conflict: the product uses MFC, rather than Bitcoin's wxWidgets.

This piece of evidence advances Frontcode's cryptography and C++/Windows tech stack from web-page descriptions to an actual installer binary carrying timestamps and corporate metadata, though authorship attribution must still remain cautious.
