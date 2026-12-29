# Justin Frankel / Gnutella Verification

## Identity and Timeline

The [Justin Frankel profile](https://en.m.wikipedia.org/wiki/Justin_Frankel) records that he was born in 1978 in Sedona, Arizona, USA, and is the author of Winamp, Gnutella, SHOUTcast, and REAPER. The source also notes that on 2000-03-14, he released Gnutella with Nullsoft colleague Tom Pepper; the two published it using Nullsoft's corporate web server without prior authorization from AOL.

This confirms that Frankel was the primary author of Gnutella, rather than merely a co-contributor on Pepper's project. His early Winamp/SHOUTcast experience also demonstrates that he already had Windows desktop/network software development experience prior to 2000.

## Code Evidence

The original 2000 source code for Gnutella/Winamp was still not obtained in this round. An archived document on the Humboldt University of Berlin historical page [Gnutella Einleitung](https://openwgt.informatik.hu-berlin.de/Gnutella_Einleitung) explicitly records that Frankel originally planned to open-source it, but AOL pulled down the Gnutella page, so the source code was never released; early protocol details relied primarily on reverse engineering and explanations from anonymous users on IRC. The page also cautiously notes that the anonymous IRC user "was thought likely to be Frankel" and cannot be treated as a verified identity. The currently attributable public C++ repository is a proxy sample from Frankel's later NINJAM/WDL ecosystem: 496 C/C++ files and 270,380 lines.

Statistical results:

- 4 spaces: 96.2%; tabs: 3.8%
- `if (x)`: 97.4%
- Allman: 51.4%
- `BOOL bFoo`: 15; `bool fFoo`: 64
- `NULL`: 9,876; `nullptr`: 0
- Pointer on type side: 14.7%; on variable side: 85.3%
- C-prefixed class names: 14
- `m_`: 60 per thousand lines

This is locally close to Bitcoin v0.1 in terms of 4 spaces, `if (x)`, Allman, NULL, and the `f` boolean prefix direction, but pointer binding and class naming do not match. Because the sample is a later collaborative project, **it cannot be used directly as Frankel's personal code fingerprint from 2000**.

## Profile Comparison

| Dimension | Result | Assessment |
|---|---|---|
| P2P Experience | Primary author of Gnutella, 2000 | Strong match |
| Windows Software | Winamp/SHOUTcast, later REAPER | Strong match |
| C++ | Later NINJAM/WDL in C++; 2000 toolchain not directly verified | Partial match |
| Birth Year | 1978 | Upper edge of profile, partial match |
| Location | Arizona, USA; later active in San Francisco/USA | Americas match, but UTC-5 uncertain |
| Low Profile | Well-known in early tech circles, relatively high public visibility later | Weak match |
| Code Fingerprint | Original Gnutella not obtained; later proxy locally close | Insufficient |
| Writing Fingerprint | No suitable 2000 personal long-form text corpus | Cannot compare |

## Conclusion

Frankel is a more definite core author of Gnutella than Tom Pepper and has a strong Windows software background; however, his 1978 birth year, Arizona/West Coast orientation, relatively high public profile, and the lack of original source code prevent him from being a strong candidate for the Bitcoin code fingerprint. His NINJAM/WDL sample can only serve as a partial style reference.
