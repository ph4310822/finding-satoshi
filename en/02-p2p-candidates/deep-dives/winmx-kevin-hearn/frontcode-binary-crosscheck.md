# Frontcode Binary Cross-Check

## Newly Acquired: `combine.exe`

Wayback snapshot: `http://www.frontcode.com/download/combine.exe`, 2001-08-07.

- PE32 Intel 80386 GUI;
- 14,848 bytes;
- 4 sections;
- PE timestamp: 2000-04-15 10:03:04 UTC;
- SHA-256: `d5f63463d8e70749d5951414be9d8a81536b75034af23b0f48e3450a77c2b134`;
- Direct imports: `MFC42.DLL`, `MSVCRT.dll`, `KERNEL32.dll`, `USER32.dll`, `SHELL32.dll`;
- Resource string: `Combine Version 0.8`;
- `CompanyName=Frontcode Technologies`;
- `FileDescription=Combine Application`;
- `InternalName=Combine`;
- `OriginalFilename=Combine.EXE`;
- `ProductName=Combine Application`;
- `ProductVersion=1, 0, 0, 1`;
- `Copyright (C) 2000 Frontcode Technologies`.

The feature description states that it generates two-word or two/three-word combinations from a plain-text file with one word per line; it is a small Windows GUI/MFC utility, not a P2P client.

## Cross-Check Significance with Serverless

Both `combine.exe` and `serverless.exe` share:

- PE32 Intel 80386 GUI;
- Direct MFC42/MSVCRT dependencies;
- Frontcode Technologies corporate copyright/version resources;
- `ProductVersion=1, 0, 0, 1`;
- 2000–2001 product timeline.

This indicates that MFC/MSVCRT is a company-wide commonality across multiple Frontcode Windows GUI products, rather than evidence that can be treated directly as Hearn's personal style. `serverless.exe` additionally uses WSOCK32 and contains host cache/connection/port strings, proving its nature as a networking component; `combine.exe` proves that the same company also released non-networking small utilities using a similar MFC product template.

## With the Bitcoin Profile

Supports: Windows x86, MFC-era C++ product environment, early 2000s.

Conflicts/Unknowns:

- These files belong to corporate products, and none carry Hearn's attribution;
- Source code is unavailable;
- Cannot measure personal indentation, brace style, naming, or class prefixes;
- Shared corporate resource templates should not be backfilled as Hearn's personal fingerprint;
- Combine is not a P2P program, so experience with its functionality cannot be counted as protocol experience.

## Conclusion

`combine.exe` provides an independent cross-sample of Frontcode's company-wide MFC/Visual C++ era product template, strengthening the "Frontcode tech stack" assessment while simultaneously weakening the likelihood of attributing MFC directly to Hearn's personal style.
