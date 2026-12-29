# Jabber/jabberd (Jeremie Miller) Verification

## Conclusion

Jabber is an important adjacent candidate with early North American network protocol experience, but jabberd is a C/Unix server whose code fingerprint differs significantly from Bitcoin v0.1; moreover, Jabber is federated instant messaging, not strictly decentralized P2P.

## Sample

Using [jabberd2/jabberd2](https://github.com/jabberd2/jabberd2): 173 C/H files, 45,866 lines. The current version is not the original 1998 code, but it retains the project's C server lineage.

## Statistics

| Feature | Bitcoin v0.1 | jabberd2 | Assessment |
|---|---:|---:|---|
| Indentation | 4 spaces, no tabs | 4 spaces 93.6%, tabs 6.4% | Partially close |
| `if (x)` | ~100% | 25.3% | ✗, `if(x)` 74% |
| Allman braces | ~55% | 20.4% | ✗ |
| Comments | `//` dominant | `//` 799, `/*` 4,865 | ✗ |
| C-prefixed classes | 76 | 0 (pure C) | ✗ |
| Pointer `Type* p` | ~91% | 2.8% | ✗ |
| `NULL` | Extensive | 3,274 | ✓ C convention |

## Profile Comparison

- Network protocol experience: ✓.
- North America: Standard sources associate Miller with the United States; the direction is acceptable.
- Birth year: ~1975; within an acceptable window direction, though it should be flagged cautiously.
- Platform: C/Unix, not Windows C++/wxWidgets.
- P2P: Federated Jabber differs from strict P2P.

**Rating: Adjacent network experience is valuable; code platform and fingerprint do not match.**
