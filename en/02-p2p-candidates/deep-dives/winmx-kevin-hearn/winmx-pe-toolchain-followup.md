# WinMX/Frontcode PE Toolchain Cross-Check

## PE Metadata

Compared `winmx250.exe`, `winmx260.exe`, `serverless.exe`, and `combine.exe`:

| File | Linker | Direct Runtimes/Dependencies | Subsystem | FileAlignment | Notes |
|---|---:|---|---|---:|---|
| `winmx250.exe` | 5.10 | USER32/KERNEL32/GDI32 | Windows GUI | 0x200 | WinZip/InstallShield self-extracting archive, containing `AppName=WinMX` |
| `winmx260.exe` | 5.10 | USER32/KERNEL32/GDI32 | Windows GUI | 0x200 | WinZip/InstallShield self-extracting archive, containing `AppName=WinMX` |
| `serverless.exe` | 6.0 | MFC42/MSVCRT/KERNEL32/USER32/WSOCK32 | Windows GUI | 0x1000 | Standalone Serverless MFC application |
| `combine.exe` | 5.10 | MFC42/MSVCRT/KERNEL32/USER32/SHELL32 | Windows GUI | 0x200 | Frontcode non-P2P GUI utility |

All files have an image base of `0x00400000`, target subsystem Windows GUI, and target version Windows 4.0.

## Interpretive Boundaries

- The PE bodies of `winmx250/260.exe` are WinZip self-extracting/InstallShield packages, not the extracted main WinMX program; their 5.10 linker, `_winzip_` section, and imports limited to USER32/KERNEL32/GDI32 primarily describe the wrapper and cannot be treated as a compiler fingerprint of the main client.
- `serverless.exe` is a standalone component; its 6.0 linker, MFC42/MSVCRT/WSOCK32, and 0x1000 file alignment show it is not at the same PE layer as the wrapper. It can serve as evidence of an MFC/Winsock networking component, but does not represent the entire toolchain of the main WinMX client.
- `combine.exe` shares the 5.10 linker and 0x200 alignment with the main installer while directly importing MFC42/MSVCRT; this supports the company-level assessment that Frontcode generally used Visual C++/MFC in 2000.
- There are no PDBs, source code, or compilation command lines; Kevin Hearn's personal build habits, authorship, or Satoshi's code fingerprint cannot be inferred from these values.

## Conclusion

The WinMX/Frontcode artifacts reveal two layers: Frontcode's InstallShield/WinZip distribution wrapper, and standalone MFC/Winsock application components. Company-level Windows/MFC toolchain evidence is strong, while individual-level provenance remains absent.
