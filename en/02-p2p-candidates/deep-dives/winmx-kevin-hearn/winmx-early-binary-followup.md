# Verification of Early WinMX Binary Artifacts

## Obtained Files

Three Frontcode/WinMX files were obtained via Wayback `id_` binary snapshots:

1. `winmx250.exe`, original URL `http://www.winmx.com/download/cnetonly/winmx250.exe`, snapshot time 2001-05-17:
   - 1,672,192 bytes;
   - SHA-256: `5eb1fb5840866f093d2e92c825d507bbd81da409d5b1491547adea5e09d9206e`;
   - PE32 Intel 80386 GUI;
   - 5 sections;
   - PE timestamp: 2001-01-09 14:09:05 UTC;
   - Strings include `AppName=WinMX`;
   - Direct imports: `USER32.dll`, `KERNEL32.dll`, `GDI32.dll`; this file does not show direct imports of MFC42/MSVCRT, which cannot be used to assert it is not MFC, as it must be considered that it may be an installer/wrapper or have static/indirect dependencies.

2. `winmx260.exe`, original URL `http://www.winmx.com/download/cnetonly/winmx260.exe`, snapshot time 2001-10-25:
   - 1,681,408 bytes;
   - SHA-256: `8938544ae718c9a4e9eb49a18e34bb9b5913d301ab9b9e9d667b23ca71846078`;
   - PE32 Intel 80386 GUI;
   - 5 sections;
   - PE timestamp: 2001-01-09 14:09:05 UTC;
   - Direct imports likewise only include `USER32.dll`, `KERNEL32.dll`, `GDI32.dll`;
   - Strings include `AppName=WinMX`.

`winmx250.exe` and `winmx260.exe` share the same build timestamp, but differ in file size and content; this shows that version resources/code still changed within the same build era, and the timestamp cannot be treated as a release date or author time.

3. `serverless.exe`, original URL `http://www.winmx.com/download/serverless.exe`, snapshot time 2001-04-16:
   - 69,632 bytes;
   - SHA-256: `4cd1c66ac68fa680e382b4ad81eec4dc2fbd4b080524c473b8838e962b76b8ea`;
   - PE32 Intel 80386 GUI;
   - 4 sections;
   - PE timestamp: 2001-04-04 19:53:52 UTC;
   - Direct imports: `MFC42.DLL`, `MSVCRT.dll`, `KERNEL32.dll`, `USER32.dll`, `WSOCK32.dll`;
   - Strings include `WINSOCK.DLL version out of range`, `Could not bind port for incoming connection from WinMX client.`;
   - Also includes network configuration strings such as remote/client connection, host cache, listen port, and IP filtering;
   - VERSIONINFO/resource strings state `Serverless Version 1.0`, `Serverless v0.12`, `Serverless MFC Application`, `InternalName=Serverless`, `OriginalFilename=Serverless.EXE`, `ProductName=Serverless Application`, `ProductVersion=1, 0, 0, 1`;
   - Copyright resource directly states `This program is copyright 2001 Frontcode Technologies. All rights reserved.`

## Serverless Network-Layer String Analysis

Strings in `serverless.exe` show that it is not merely a GUI shell, but contains multiple categories of network state/configuration entry points:

- UDP: creating, binding, setting UDP socket mode, receiving and ignoring UDP messages from specific IPs;
- transfer request: `trans req connections`;
- command connection: listening on the command connection port and rejecting by IP;
- client connection: limiting incoming client connections by user, password, IP, and total count;
- remote connection: manually adding, rejecting IPs, rejecting by connection count threshold, and actively establishing remote connections;
- peer cache: displaying/saving the peer cache in `IP:Port` format;
- shared file list: sending the shared file list to the server.

These strings support the architectural judgment that "WinMX/Serverless is a component with multiple connection roles, a host/peer cache, and inbound/outbound connection management." However, they are UI/error/configuration text inside the binary, which does not equate to protocol source code, nor can they alone prove that every feature was fully enabled in the released version.

## Boundaries Regarding Kevin Hearn

These files originate from the official Frontcode/WinMX domain and are compatible with Hearn's role as President of Frontcode and lead on the WinMX rewrite, but they contain no Hearn name, signature, or source code provenance. Therefore:

- They can serve as product-level evidence of Frontcode/WinMX Windows x86/networking components;
- `serverless.exe` can serve as evidence of MFC/Winsock, UDP, peer-cache, and connection management components;
- They cannot serve as Hearn's personal code fingerprints;
- The specific style, timing, or network implementation of `serverless.exe` cannot be attributed directly to Hearn;
- The 2001 PE timestamps cannot be used to directly infer a timezone overlap between Hearn and Satoshi.

## Comparison with Bitcoin v0.1

Supported commonalities: Windows x86, native GUI, early-2000s C++ product background, network connectivity.

Unverified items: 4 spaces, `if (x)`, K&R, `//`, `NULL`, C-prefixed classes, `bool fFoo`, wxWidgets.

Therefore, these artifacts raise the **project-level technical authenticity** of Hearn/WinMX, but do not cross the critical threshold of "personal source-code fingerprints."
