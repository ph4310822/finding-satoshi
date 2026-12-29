# I2P / jrandom Verification

## Conclusion

I2P's anonymous/pseudonymous development model resembles the behavioral profile of a "low-exposure P2P protocol author," but its code is in Java and the project does not follow a North American Windows C++ path. It cannot serve as a code candidate for Satoshi, and can only serve as a behavioral reference for anonymous authorship.

## Sample

Using the public [i2p/i2p.i2p](https://github.com/i2p/i2p.i2p) repository: 1,956 Java files, ~479,906 lines.

## Characteristics

- 4-space indentation is significantly more common than tabs, though ~52,810 lines still begin with tabs.
- Java `if (` appears ~33,701 times, and `if(` appears 957 times.
- `//` comments: 51,228; `/*` comments: 19,283.
- 3,006 Java classes; no comparable metrics for C++ pointers, C-prefixed classes, NULL, Hungarian notation, etc.

## Profile Comparison

- Low-exposure/pseudonymous P2P: ✓ Very close behaviorally.
- Anonymous routing/protocol design: ✓ Strong.
- Windows C++/wxWidgets: ✗ Java.
- Birth year, identity, time zone: Unverifiable.

**Rating: Behavioral profile has reference value; code profile is a hard conflict; excluded from candidate ranking.**
