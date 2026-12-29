# Arvid Norberg / libtorrent Code Fingerprint Verification

## Conclusion

libtorrent is a C++ P2P networking core whose code skeleton exhibits several striking overlaps with Bitcoin v0.1: although 4-space indentation statistics are dominated by tabs, `if (x)` is 99.7%, Allman braces are 54.4%, type-side pointers are 88.1%, and `m_` is 82.6/1k lines. However, it uses a modern C++/Boost style with `nullptr` and extensive `using namespace`, and the author's Swedish background does not match the time zone. It is not a Satoshi Nakamoto candidate, but it demonstrates that these local C++ conventions are not uncommon in P2P networking libraries.

## Sample

Public [arvidn/libtorrent](https://github.com/arvidn/libtorrent): 813 C/C++ files, 247,659 lines. The current codebase is much later than the initial 2003 version and cannot be directly attributed to the early author, but it can serve as a code-family reference.

## Statistics

| Feature | Bitcoin v0.1 | libtorrent | Assessment |
|---|---:|---:|---|
| `if (x)` | ~100% | **99.7%** | ✓ |
| Allman braces | ~55% | **54.4%** | ✓ |
| Pointer `Type* p` | ~91% | **88.1%** | ✓ |
| `m_` | 95.5/1k lines | 82.6/1k lines | ✓ Close |
| Indentation | 4 spaces, no tabs | tabs 97.7% | ✗ |
| Comments | `//` dominant | `//` 36,612 | ✓ |
| C-prefixed classes | 76 | 1 | ✗ |
| `NULL`/`nullptr` | 446/0 | 4/**1,802** | ✗ |
| `bool fFoo` | 139 | 0 | ✗ |

## Profile Comparison

Strong P2P/C++/networking core; however, modern Boost/C++11 conventions, Swedish time zone, author public visibility, and lack of Windows GUI code exclude it from the target candidates.
