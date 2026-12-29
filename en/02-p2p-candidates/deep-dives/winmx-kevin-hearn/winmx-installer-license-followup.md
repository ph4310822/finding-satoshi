# WinMX 2.5/2.6 Installer Metadata and License

## DATA.TAG

Internal `DATA.TAG` from two InstallShield packages retrieved from the official domain via Wayback:

WinMX 2.5:

```text
Company=Frontcode Technologies
Application=WinMX
Version=2.5
Category=Internet Tool
```

WinMX 2.6:

```text
Company=Frontcode Technologies
Application=WinMX
Version=2.6
Category=Internet Tool
```

## Network Architecture Description in the License

The internal `license.txt` in WinMX 2.6 states:

- WinMX/Frontcode does not own or control file sharing servers;
- WinMX is a client that connects to file sharing servers around the world;
- peer cache servers do not index file lists;
- peer cache servers do not enable WinMX/Frontcode to control or monitor users;
- the sole purpose of the peer cache is to reflect user IP addresses to other WinMX users for direct connection;
- software ownership and intellectual property belong to Frontcode Technologies;
- the license is governed by the laws of the Province of Ontario, Canada.

## InstallShield CAB Extraction Attempts

In this round, the outer WinZip package of `winmx260.exe` was unpacked, yielding 10 `data*.cab` files, `_sys1.cab`, and `_user1.cab`. These are not in standard Microsoft Cabinet format, but rather InstallShield 6-style `ISc(` containers; the system only has `bsdtar`, which cannot list or extract them directly. Installer script/filename metadata such as `WinMX.exe`, `Mfc42.dll`, `MSVCRT.DLL`, `MSVCIRT.DLL`, and `<TARGETDIR>\WinMX.exe` can be found by searching inside `data1.cab`/other CABs, but the actual `WinMX.exe` PE could not be reliably extracted.

Consulted the [InstallShield CAB Format Documentation](https://fileformats.archiveteam.org/wiki/InstallShield_CAB): this format is a proprietary compressed container for InstallShield 5/6 using zlib and cannot be treated as a Microsoft CAB; recommended tools include `i6comp` and `unshield`.

In this round, a manual build from [unshield source](https://github.com/twogood/unshield) was attempted in the current macOS environment because the system lacked cmake, cabextract, unshield, or i6comp. Compilation was not completed: it requires generating CMake config headers and OpenSSL headers, and manual configuration still ran into macro issues such as `SIZE_FORMAT`. No claim of extraction success was made, and no workspace project files were modified; tool attempts were conducted only in `/tmp`.

Therefore, the 5.10 linker of the outer installer `winmx250/260.exe` cannot be treated as a main-client fingerprint. The installer script's references to MFC42/MSVCRT/MSVCIRT show that the WinMX installation deploys the Microsoft C++ runtime libraries, but this is still not direct import evidence from the main program PE.

## Alignment with the Bitcoin Profile

Matches:

- 2001;
- Native Windows Internet Tool;
- P2P direct connection, peer cache, IP discovery;
- Ontario law and company location clues are consistent with Hearn's Ontario records;
- InstallShield script references MFC42/MSVCRT/MSVCIRT, consistent with Frontcode's Windows C++ product line.

Limitations:

- The license is legal/product copy, not a personal writing sample of Hearn;
- Does not prove Hearn authored the license or programmed the peer cache implementation;
- Contains no main-client source code, PDB, or personal coding style;
- The actual `WinMX.exe` has not yet been obtained, so implementation details cannot be inferred from CAB filenames.

## Conclusion

The `DATA.TAG`, license, and InstallShield file metadata from the WinMX 2.5/2.6 installers anchor Frontcode, versioning, Ontario law, the peer-cache/direct-connection architecture, and C++ runtime deployment in primary artifacts. This strengthens project-level timeline and architectural provenance for Hearn/WinMX, but cannot cross the boundary into individual code attribution.
