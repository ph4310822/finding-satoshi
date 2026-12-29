# Bryan Mayland / Gnutella clone Verification

## Author and Source Code

The old CapnBry site preserves [Gnutella protocol reference](http://capnbry.net/gnutella/protocol.php), [My clone](http://capnbry.net/gnutella/my_client.php), and `src.zip`. The copyright header of `gnutellatrans.pas` directly states:

```text
Copyright (C) 2000, Bryan Mayland
Created 2000.
CapnBry gnutella transport algorithm
```

The source code is Delphi 5/Pascal and WinSock/VCL, not C++. This remains a hard conflict with Bitcoin v0.1.

## Clone Provenance Boundaries

Mayland's protocol page explicitly states that he began writing a program that "utilizes the gnutella protocol (as of version 0.48)"; it describes `GNUTELLA CONNECT/0.4`, `GNUTELLA OK`, TTL/hop count, GUID, 0x80 query, 0x81 response, HTTP `/get/`, and 0x40 push. The page refers to it as his own clone/transport component rather than the original Nullsoft source code.

The page also explains in the first person:

- `--` "for the C guys";
- the C-style TTL example `if (--hdr.TTL)`;
- "my source code".

This proves that Mayland is the actual author of the protocol reverse-engineering and clone, but his Pascal implementation cannot be attributed to Frankel/Pepper, nor can Mayland's code style represent the original Nullsoft client.

## Comparison Against the Satoshi Profile

- Tampa, Windows network development, and early P2P: match;
- 2000s era, low exposure, independent clone: match;
- Delphi/Pascal: hard conflict;
- The code contains C networking concepts and protocol understanding, but is not a C++ implementation;
- Authorship of the original Gnutella should still be retained as Frankel/Pepper, while Mayland was among the first reimplementation/clone authors.

## Conclusion

Mayland's provenance boundaries have been further clarified: he was the 2000 Delphi clone/transport author for Gnutella v0.48, rather than the original Nullsoft code author. His protocol documentation is valuable for early Gnutella behavior, but cannot serve as a personal code proxy for Tom Pepper, Justin Frankel, or Satoshi.
