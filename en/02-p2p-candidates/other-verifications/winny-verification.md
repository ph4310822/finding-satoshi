# Winny / Isamu Kaneko Verification

## Conclusion

Winny is a highly relevant solo Windows C++ P2P project, and the code sample is partially close to Bitcoin v0.1 in `if (x)`, C-prefixed class names, `NULL`, etc.; however, it uses tabs almost exclusively, K&R same-line braces, heavy `m_` member-variable prefixes, a different pointer asterisk placement, and the author was in Japan. Overall it cannot match Satoshi, but it is currently the sample most worth documenting for "very similar platform, locally similar code, mismatched time zone."

## Sample

Uses [loadletter/Winny-p2p](https://github.com/loadletter/Winny-p2p); the repository description states it is a copy/rewrite of Winny source code for historical purposes, **not undisputed official source code**. Statistics cover 182 C/C++ files and 78,043 lines.

## Statistics

| Feature | Bitcoin v0.1 | Winny Sample | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, 0 tabs | tabs **99.7%** | ✗ Strong conflict |
| `if (x)` | ~100% | **99.0%** | ✓ Strong |
| Allman braces | ~55% | **17.4%** | ✗ |
| `//` comments | Dominant | `//` 3,887; `/*` 891 | ✓ Consistent direction |
| C-prefixed class names | 76 | 20 | ✓ Partial |
| `m_` | 95.5 per 1,000 lines | **289.8 per 1,000 lines** | Overused / different style |
| Pointer `Type* p` | ~91% | 25.9% | ✗ |
| `NULL`/`nullptr` | 446/0 | 90/0 | ✓ |

## Profile Comparison

- Solo / low exposure / Windows C++ / P2P: Strong match.
- Birth/life dates: Public record of 1971–2013, within the window.
- Time zone: Japan, conflicting with Satoshi's Americas activity times.
- Source code: The repository itself labels it as a copy or rewrite, so all details cannot be unconditionally attributed to Kaneko.

## Rating

**Platform and project profile: Strong; Local parentheses/class names: Close; Indentation/braces/pointers: Conflict; Time zone: Hard conflict; Source attribution: Disputed.**
