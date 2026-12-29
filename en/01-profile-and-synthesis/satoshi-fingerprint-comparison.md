# Satoshi Nakamoto Candidates: Three-Axis Comparison of Code Fingerprint × Textual Fingerprint × Cypherpunk Participation

> Data baseline: whowrotebitcoin-style code-style scoring (against the v0.1 original codebase feature set) + published stylometric research and community participation facts.
> All entries represent **statistical similarity**, not proof of identity.

## I. Summary Table

| # | Candidate | Code Score (Raw) | Code Score (Converted %) | Textual/Linguistic Fingerprint | Cypherpunk Participation | Key Shortcomings |
|---|--------|---------------|-----------------|----------------|---------------|---------|
| 1 | Michael Stokes | 11/12 | 92% | No published positive studies | None (not active on the mailing list) | Indentation/whitespace details do not match; no corroborating textual evidence |
| 2 | Vincent Falco | 9/11 | 82% | No published studies | None | BearShare source code is closed-source, so the C-prefix trait cannot be verified; lacks textual evidence |
| 3 | Wei Dai | 8.5/11 | 77% | Medium (b-money 1998 is frequently compared; terminology overlaps, though stylistic differences are pronounced) | High (author of b-money, on the mailing list) | Not a Windows-first coding style; no C-prefix, no Hungarian notation; personally denied |
| 4 | Gavin Andresen | 8.5/12 | 71% | None | None (entered only after 2010) | Unix style rather than MFC; potentially reverse-"contaminated" by Satoshi Nakamoto's later influence |
| 5 | Len Sassaman | 4.5/9 | 50% | Low-to-medium (2024 HBO claim, relying mainly on social/timeline links; thin linguistic evidence) | High (Mixmaster anonymous remailer, protégé of Chaum) | Mainly wrote C with heavy block comments; low code score |
| 6 | Paul Le Roux | 5.5/12 | 46% | Low (has proponents, no peer-reviewed conclusions) | None (no overlap with the circle) | C-leaning rather than C++; large block comments + tabs |
| 7 | Jed McCaleb | 4.5/11 | 41% | None | None | camelCase naming, tabs, non-MFC paradigm |
| 8 | Adam Back | 1/12 | 8% | High (primary target of a recent NYT investigation, with stylometry as the core argument; publicly denied by himself) | Very high (Hashcash, core figure of the cypherpunks) | Nearly opposite on the code side: C, underscores, tabs, contrary to the MFC approach |
| — | Kevin Hearn | Unscorable | — | No public comparison conducted | No record | WinMX/Tixati are closed-source, so insufficient code is obtainable → classified as a "lead to explore" rather than a conclusion |

## II. Three Methodological Issues to Note

1. **Inconsistent denominators → rankings themselves are unstable.** Stokes 11/12, Falco 9/11, and Sassaman 4.5/9 use different total feature counts. By raw score: Le Roux (5.5) > Sassaman (4.5); by percentage: Sassaman (50%) > Le Roux (46%). **Changing the normalization method on the exact same dataset flips the rankings**, while the denominator size is largely just a proxy variable for "how much code was available for comparison."
2. **The feature set has built-in circular reasoning.** This metric heavily weights Windows / MFC / Hungarian notation / C-prefix / Allman braces — which amounts to first encoding "Satoshi is a Windows MFC C++ developer" into a scorecard, and then letting Windows MFC developers score high. A high score demonstrates **fit with a prior assumption**, not fit with Satoshi Nakamoto.
3. **The two fingerprint sets show virtually no overlap across candidates.** Those with high code scores (Stokes / Falco / Andresen) have no positive evidence in textual studies or cypherpunk circles; those with strong textual/community evidence (Back / Dai / Sassaman) score medium-to-low or even rock-bottom on code scoring. **Combining them with weights into a single composite score only obscures this contradiction and creates false precision** — it is advisable to keep them as two orthogonal axes rather than compressing them into a single number.

## III. Scope and Limitations

- whowrotebitcoin is a single website's custom metric, not an academic standard; rankings change if you switch tools or feature sets.
- BitOK's large-scale search found no reliable code-author match; its finding that "code style points to a Microsoft/Windows background" is only a domain-level clue, not a specific individual.
- Stylometry has a high error rate in short texts and deliberate obfuscation scenarios; the researcher cited by the NYT also emphasized that it cannot be used alone to reach a definitive conclusion. Adam Back has publicly denied the claim.
- To date, there is no public case where "both code fingerprint and textual fingerprint hit the same person." A high score on any single axis does not constitute proof.

## References

- NYT investigation pointing to Adam Back (Chinese coverage): https://foresightnews.pro/article/detail/96263
- Critique of the strength of the NYT evidence: https://bravenewcoin.com/zh-CN/insights/new-york-times-names-adam-back-as-bitcoins-creator-but-the-evidence-falls-short
- BitOK: Coverage of "code style points to Microsoft": https://www.bitgetapps.com/bg/news/detail/12560606245499
