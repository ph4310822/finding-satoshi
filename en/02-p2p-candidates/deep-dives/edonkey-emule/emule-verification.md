# eMule Code Fingerprint Verification

## Conclusion

eMule is a candidate with a **platform/timezone mismatch, yet whose coding habits are much closer than Rohrer's**. It is explicitly a Windows C++/MFC project by a German developer; therefore, it cannot serve as a strong candidate for the profile, but the code data shows that "several habits of Bitcoin v0.1" do not exist exclusively among North American developers.

## Sample

The sample is the public GitHub mirror [can2020/eMule0.50a-Sources](https://github.com/can2020/eMule0.50a-Sources), consisting of 738 C/C++ files and 236,052 lines of code. It is source code from the 0.50a era rather than the original 2002 Merkur version, so it is used only to assess the continuing style of the eMule codebase family and all statistics cannot be directly attributed to the original author.

## Code Statistics

| Feature | Bitcoin v0.1 | eMule 0.50a | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, 0 tabs | **91.1%** tabs | ✗ Strong conflict |
| `if (x)` | ~100% | **86.7%** | ✓ Close |
| `if ( x )` | Present in small amounts | 2.8% | ~ |
| Allman braces | ~55% | **45.8%** | ✓ Close |
| Comments | `//` dominant, very few `/*` | `//` 66,149; `/*` 4,339 | ✓ Directionally consistent |
| `BOOL bFoo` | 0; `bool fFoo` 139 | `BOOL bFoo` 410; `bool fFoo` 35 | ✗ Different naming convention |
| `nX/strX/pszX` | Frequent | 34.9/29.3/9.1 per 1,000 lines | ✓ Close |
| `m_` | 95.5/1,000 lines | **131.4/1,000 lines** | ✓ |
| C-prefixed class names | 76 | **387** | ✓ |
| Pointers `Type* p` | ~91% | **67.7%** | Partially close |
| `NULL`/`nullptr` | 446/0 | 5,812/0 | ✓ |

## Profile Comparison

- **P2P experience**: Strong (eMule since 2002).
- **Windows C++**: Strong, but explicitly **MFC**, whereas a search of Bitcoin v0.1 yields 0 MFC references.
- **Timezone**: Germany/Europe, which does not match the North American fit for Satoshi's active hours.
- **Birth year**: The birth years of Merkur / early core developers cannot be reliably verified.
- **Code fingerprint**: Aside from tab indentation and `BOOL bFoo`, `if (x)`, the Allman ratio, `//` comments, Hungarian notation, C-prefixed class names, `m_`, and `NULL` are all noticeably closer than Rohrer.

## Conclusion Rating

**P2P experience: Strong; Local code style: Moderately strong; Platform: Conflict (MFC); Timezone: Conflict; Identity/birth year: Insufficient.**

eMule cannot enter North America Tier A, but it highlights an important methodological issue: one cannot infer that all coding styles are dissimilar merely from "used MFC". Going forward, platform frameworks (wxWidgets/MFC) and core C++ habits should be scored separately.
