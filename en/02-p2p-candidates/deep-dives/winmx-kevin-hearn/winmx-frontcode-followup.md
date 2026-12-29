# WinMX / Frontcode Archival Archaeology Follow-up

## New Binary Evidence

Most Wayback requests for Frontcode downloads returned 429, but `QuickClose.exe` (10,240 bytes) was successfully obtained. It is an executable PE32 Intel 80386 Windows GUI program with a PE timestamp of **2000-06-14 20:03:36 UTC**.

Static strings and the import table contain:

- `MFC42.DLL`
- `MSVCRT.dll`
- `__CxxFrameHandler`
- `__dllonexit`

This proves that at least one legacy Frontcode utility used a **Visual C++/MFC 4.2-era Windows C++ runtime environment**, rather than Delphi or Java. It is not the main WinMX client, nor does it contain internal author names or copyright strings, so it cannot be treated directly as a personal source-code fingerprint of Kevin Hearn; however, it advances Frontcode's physical tech stack from "high probability of native Windows" to "at least one year-2000 utility is MSVC/MFC."

Frontcode's Wayback CDX also lists product pages such as `products/mcrypt10b.html` and `products/cgrab10.html`, but current page requests are blocked by Wayback 429 responses, and the product description body text has not yet been obtained.

## WinMX Main Program Mirror Status

OldVersion's WinMX 3.31 page lists a continuous series of historical versions: 3.54 Beta 4, 3.53, 3.30, 3.22, 3.20, 3.10, 3.0 beta, 2.6, etc., and shows a file size of approximately **752 KB** for 3.31. The page has a `/software/download/file/39659/` download entry point, but the current mirror returns an empty response/connection error, and no installer was obtained.

Softking's WinMX 3.31 mirror page records:

- Windows software;
- File size approximately **0.65 MB**;
- Page update date **2003-10-22**;
- Official website listed as Frontcode Technologies.

The URL encoded by its download button currently returns the Softking homepage HTML rather than a PE file, so this mirror cannot be treated as an obtained main client. Currently, only `QuickClose.exe` is available for PE inspection.

## Significance for the Bitcoin Profile

- Era: year 2000, consistent with pre-Bitcoin experience.
- Platform: Win32 GUI, consistent with the Windows direction.
- Toolchain: MSVC/MFC, consistent with Bitcoin's C++ era, though MFC cannot prove Hearn used Bitcoin's wxWidgets style.
- Code style: Only a binary exists for QuickClose, making it impossible to measure indentation, bracing, naming, and comments.
- Authorship: unknown; this utility cannot be attributed directly to Kevin Hearn.

The previously confirmed WPNP/supernode/host-cache evidence remains valid; this document now records both the protocol archive and a timestamped Frontcode PE sample.
