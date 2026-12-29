# I Cracked Satoshi's Original Whitepaper PDFs, the Last Cryptographic Shot at His Real Name

- **Author**: Conor (`@jconorgrogan`)
- **Published**: 2026-12-26T15:53:54Z (11:53 PM · Dec 26, 2026)
- **Source URL**: https://x.com/jconorgrogan/status/2136853014677733380
- **Verifier Repository**: https://github.com/jconorgrogan/bitcoin-whitepaper-pdf-id-verifier
- **Captured**: 2026-12-29

---

## TL;DR

When Satoshi exported the Bitcoin whitepaper in OpenOffice 2.4, Windows XP normally buried the user's real account name (`C:\Documents and Settings\<Name>\...`) inside a scrambled 32-character PDF fingerprint.

We cracked all three original whitepaper PDFs (Oct 3, 2008 draft, Nicholas Bohm's Nov 11, 2008 court copy, and Mar 24, 2009 final). All three resolved bit for bit to the exact same bare folder: `file:///d:/tmp`.

Zero Windows username leaked, all three hit exact 64 Hz Windows XP clock ticks (strongly authenticating the Nov 2008 court copy), and anyone can verify all 384 bits offline in under a second here:
https://github.com/jconorgrogan/bitcoin-whitepaper-pdf-id-verifier

Satoshi was an opsec god. It's fitting that he covered his bases here, probably of the last true verifiable ways he could have tripped up. I have spent years tearing through every bit of evidence I could find, plus dozens of other unreleased findings I will not bore you with here. The discipline behind all of it was legit. After all of it, I still have no idea who Satoshi is. For the best!

## Context

When Satoshi Nakamoto exported the original Bitcoin whitepaper in OpenOffice 2.4, the software stamped a hidden 32-character digital fingerprint into the bottom of every PDF.

Unbeknownst to most people, Windows XP normally buried the computer owner's real account name inside that scrambled fingerprint.

For years, cracking it was the last genuine cryptographic shot at finding Satoshi's real name. Had Satoshi left Windows XP defaults alone, reversing that hash could have revealed a path like:

`C:\Documents and Settings\JohnSmith\Local Settings\Temp\...`

We just cracked all three original Bitcoin whitepaper PDFs bit for bit. What came out was not a name at all.

## How OpenOffice 2.4 Buried the Folder Path

When OpenOffice 2.4 exported a PDF on Windows XP, it saved a temporary copy on disk and generated a unique document ID (`/ID`) by running an MD5 hash over three things glued together:

- The exact export time, down to the millisecond.
- The exact local folder path of that temporary file.
- Basic document metadata (Writer, OpenOffice 2.4, and the creation date).

You cannot mathematically "decrypt" an MD5 hash. The only way to recover the hidden inputs is to reconstruct OpenOffice's exact byte layout and brute-force candidate milliseconds, temp-file slot numbers, and folder paths until the output matches down to the last bit.

## What Came Out of All Three Originals

There are three known authentic Satoshi whitepaper PDFs:

- **October 3, 2008 (`2008-10-03-nakamoto-bitcoindraft.pdf`)**: The early pre-release draft.
- **November 11, 2008 (`bitcoin-nb1.pdf`)**: The copy emailed to British lawyer Nicholas Bohm, later entered in court as COPA Exhibit NB1.
- **March 24, 2009 (`bitcoin.pdf`)**: The canonical whitepaper hosted on Bitcoin's website.

All three resolved bit for bit (384 out of 384 bits exact) to the exact same bare folder:

- Oct 3, 2008 draft: `file:///d:/tmp/svi9d.tmp/svial.tmp` (140 ms)
- Nov 11, 2008 court copy: `file:///d:/tmp/svnpe.tmp/sv55.tmp` (828 ms)
- Mar 24, 2009 final: `file:///d:/tmp/sv32m.tmp/sv33g.tmp` (203 ms)

Every single one came out of `d:\tmp`.

## Three Things This Proves

1. **Zero Windows username ever leaked.** Every byte that went into all three PDF identifiers is now accounted for, and there is no account name anywhere inside them. That door to Satoshi's real identity is closed for good.
2. **All three drafts match the exact same Windows XP clock signature, strongly authenticating the November 2008 court copy.** Those three millisecond timestamps (140 ms, 828 ms, and 203 ms) are not random. Standard multiprocessor Windows XP machines ticked their system clock in exact 15.625 ms (64 Hz) steps.

   All three whitepaper exports land on exact truncated 64 Hz Windows XP ticks (9/64, 53/64, and 13/64), a 1-in-3,815 shot by chance, matching the same 64 Hz ticks found in the original Bitcoin 0.1.0 release archive. Paired with the identical lowercase `d:\tmp` path, identical blank author fields, and the November copy's slot wraparound (consistent with OpenOffice Quickstarter staying open, a habit Satoshi later mentioned in emails), Nicholas Bohm's court copy passes every single check alongside the October and March editions.
3. **Satoshi's environment leaked zero personal path data before Bitcoin even launched.** To stay honest about intent, routing `%TMP%` to `d:\tmp` fits two explanations: an old-school Windows/Unix C++ habit (compilers like MinGW and DJGPP hated spaces in Documents and Settings), or deliberate isolation on a separate partition or encrypted container. Either way, across nearly six months of whitepaper exports, zero personal path data ever escaped.

## Verify All Three Yourself in 10 Seconds

You do not need to trust a single claim here. I pushed a zero-dependency Python verifier to GitHub along with all three reference PDFs and their SHA-256 hashes:

https://github.com/jconorgrogan/bitcoin-whitepaper-pdf-id-verifier

## Satoshi Was an OpSec Legend

Zoom out at what Satoshi was doing before Bitcoin even had a single outside user:

He was manually injecting fake Mac Mail headers into Windows Thunderbird, manually toggling his Windows XP timezone between whitepaper exports (-07, -08, -06), stripping author fields, scrubbing upload timestamps, registering domains through anonymous resellers, and exporting every single draft out of a username-free `d:\tmp` folder.

Nearly two decades later, even after cracking the hidden cryptography inside all three original whitepapers, there is still not a single trace of his name inside. An absolute legend.
