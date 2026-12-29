# LimeWire Early Source Code Verification

## Conclusion

LimeWire's source code proves it was a large-scale early Gnutella/P2P Java team rather than the Windows C++/wxWidgets path in Satoshi's profile. It is not suitable as an individual candidate, and founder Mark Gorton should be treated separately from the actual coders.

## Sample

Using `limewire (1).zip` from a public mirror, internal file timestamps are mainly from 2002–2006; once extracted, it contains 1,309 Java files and approximately 232,329 lines.

## Statistics

- Approximately 52,300 lines starting with tabs and approximately 141,510 lines starting with 4 spaces: mixed indentation.
- Java `if (...)` appears approximately 9,835 times; there are a small number of extra spaces inside parentheses.
- `//` and `/*` comments are roughly split in half (15,491 vs. 15,140).
- 2,678 Java classes; no comparable C++ prefixed classes, pointers, NULL, or Hungarian variable metrics.

## Profile Assessment

- P2P: Strong; long-term maintenance of a Gnutella client.
- Platform: Java, not Windows C++/wxWidgets.
- Individual attribution: The public source code allows studying team code, but cannot be attributed to Mark Gorton; the roster of early LimeWire coders still needs to be excavated from CVS commit logs/litigation records.
- Timezone: The company was based in New York, USA, though individual authors should not be inferred from this.

**Rating: Strong P2P; hard conflict on code platform; individual identity cannot be directly attributed.**
