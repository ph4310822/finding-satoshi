# Gnucleus / GnucDNA Verification

## Conclusion

Gnucleus cannot serve as a positive match for code fingerprinting. The verifiable early Gnucleus project is a **Microsoft Foundation Class Library (MFC) / Visual C++ AppWizard** project; this conflicts with Bitcoin v0.1's wxWidgets/Win32, non-MFC profile. The full CVS source code could not be downloaded in this round, so exact 12-item statistics are not fabricated for now.

## Verified Sources

- [Official Gnucleus Source Documentation](https://www.gnucleus.org/Gnucleus/dev/source.html): The project uses SourceForge CVS; source modules include `Gnucleus`, `GnucleusR2`, `GnucleusR3`, and `GnucDNA`, and the build instructions require opening `Gnucleus.sln` using Microsoft Visual Studio.
- [Official GnucDNA Source Documentation](https://www.gnucleus.org/GnucDNA/docs/source.html): Lists the CVS root path as `/cvsroot/gnucleus`; the networking core was later split out from GnucleusR2 into GnucDNA.
- The file directory of the old source mirror [Gnucleus_Source](https://www.dssz.com/1647524.html) contains typical MFC AppWizard files such as `Gnucleus.dsp`, `Gnucleus.dsw`, `StdAfx.h`, `MainFrm.h`, `GnucleusDoc.h`, and `ChildFrm.h`. Its page description explicitly states "based on the Gnutella protocol, written in MFC."
- The source preview on the CSDN mirror preserves the original Microsoft AppWizard text: `MICROSOFT FOUNDATION CLASS LIBRARY : Gnucleus`, `AppWizard has created this Gnucleus application`, and mentions `MFC42XXX.DLL`. This rules out earlier speculation that it "might be WTL, non-MFC."
- The official homepage retains the contact address `swabby@c0re.net`, but no primary identity evidence sufficient to prove "Swabby = John Marshall" was found in this round; therefore, the author's name remains marked as **candidate attribution, pending verification**.

## Axis-by-Axis Comparison Against the Profile

| Axis | Gnucleus | Assessment |
|---|---|---|
| P2P experience | Gnutella client; GnucDNA is an independent networking core | ✓ |
| Windows desktop | Clearly a Visual Studio/Windows project | ✓ |
| C++ | `.dsp/.dsw/.sln`, MFC AppWizard, C++ project | ✓ |
| wxWidgets / non-MFC | Explicitly uses MFC | **✗ Hard conflict** |
| Birth year | No reliable public records found | ? |
| Location/Time zone | `swabby@c0re.net` cannot prove location | ? |
| Low exposure | Very low | ✓ |
| Source code comparability | Historical CVS pointers still exist, but CVS/WebCVS returned 403 in this round and mirror downloads require login | Partially restricted |

## Code Style Assessment

Because the full source code could not be obtained, only a conservative assessment is made in this round:

1. MFC AppWizard projects typically include `StdAfx.h`, `CChildFrame`/`CDocument`/`CView` structures, and resource classes, indicating that its GUI/project skeleton differs in direction from Bitcoin v0.1's wxWidgets/handwritten Win32 approach.
2. This is not merely a difference in library choice: static search of Bitcoin v0.1 for MFC yields 0 results, whereas Gnucleus's legacy project metadata uses MFC as the project foundation.
3. Consequently, even if its networking core might contain C++ details similar to Satoshi's, Gnucleus cannot be labeled a "strong non-MFC match."

## Current Rating

**P2P experience: strong; Windows C++: strong; Low exposure: strong; Code profile: weak/conflicting; Identity, birth year, time zone: unverified.**
