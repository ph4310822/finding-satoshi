# Birth Year Source Audit: One Same-Name Conflation + Systemic "Single Wikipedia Source" Issue

The birth year column in Shortlist v2 has multiple entries marked **[V]**, but those [V] tags actually only indicate that "a certain page was opened in this round," which is not equivalent to "having a primary birth record." In this round, we cross-checked each Wikimedia entity used in the shortlist one by one, discovering **one critical error that must be corrected**, as well as a batch of birth years that can **only be considered single Wikipedia sources**.

## 1. Must Be Corrected: Kevin Hearn's 1969-07-03 / Grimsby Belongs to **Another Person of the Same Name**

Row 2 of Tier A in the shortlist states:

> **1969-07-03 (secondary, pending independent verification)** … Ontario, Canada (Grimsby/Windsor, UTC-5)[V]

Chain of evidence from this round:

1. The [Wikidata Q3492567](https://www.wikidata.org/wiki/Q3492567) entity cited in `kevin-hearn-verification.md` has `P569` (date of birth) = **1969-07-03**, `P19` (place of birth) = **Q424901**.
2. The English label for `Q424901` is **Grimsby**, with description **"town in Niagara Region, Ontario, Canada"** — this is precisely the source of "Grimsby" in the shortlist.
3. However, the remaining fields of this entity clearly point to a **musician**: `P106` = singer (Q177220) + guitarist (Q753110), `P463` = **member of Barenaked Ladies** (Q6396476), `P345` = IMDb `nm0372498`, `P1953` = Discogs artist 778047, `P434` = MusicBrainz artist ID, `P18` = `KevinHearn2.jpg`, `P69` = two music conservatories.
4. The corresponding English Wikipedia article `Kevin Hearn` directly states in its short description **"Canadian musician (born 1969)"**, `birth_date = {{birth date and age|1969|7|3}}`.
5. The only reference for this `P569` is `P143` (**imported from English Wikipedia**, Q328) — i.e., a Wikipedia self-reference, with no independent birth record.

**Conclusion: The Kevin Hearn of WinMX/Frontcode/Tixati has no Wikipedia article at all. The 1969-07-03 birth date and Grimsby in the shortlist came from Barenaked Ladies guitarist Kevin Hearn, which is a same-name conflation and must be removed from Hearn's profile.**

Cascading impacts:

- **Hearn's "generation" hard threshold (born circa 1965–1978) is downgraded from "✓ (secondary)" to completely unverified**;
- Both the assessment of Hearn in Shortlist §0 Hard Threshold 4 and the birth year / birthplace columns in Tier A Row 2 must be revised;
- His "Ontario, Canada" attribution **still holds, though not based on Wikidata**, but rather on other evidence: the English Wikipedia `WinMX` article states it was written in 2000 by Kevin Hearn (President of Frontcode Technologies) in **Windsor, Ontario**; WinMX 2.6 `license.txt` specifies that the laws of the Province of **Ontario** govern; Canadian federal corporate registry records show that the director and >75% controlling shareholder of Tixati Software Inc. (incorporated 2009-06-28, registered in Toronto) is Kevin Hearn. → **UTC-5 holds as a baseline**, and this point is unaffected.

## 2. Systemic Issue: Multiple Birth Years Can Only Be Considered "Single Wikipedia Source"

Cross-checking the `birth_date` in the English Wikipedia article body and its lead-section citations entry by entry:

| Candidate | Shortlist Basis | Actual Wikipedia Text | Lead-Section Citations | Audit Conclusion |
|---|---|---:|---:|---|
| **Kevin Hearn** | 1969-07-03 [V] | 1969-07-03 | 1 | **Same-name conflation, invalidated** (see above) |
| **Tom Pepper** | 1975-08-24 [V] | `born August 24, 1975, in Des Moines, Iowa` | Article **References section is empty** | Single Wikipedia source, no footnotes → cannot serve as hard-threshold evidence (consistent with the "Grade C" judgment in the previous round's `p2p-code-audit-round1.md`) |
| **Ludvig Strigeus** | 1981-01-15 [V] | 1981-01-15 | **0** | Single Wikipedia source, no citations in lead section → can only be treated as a clue (fortunately he is an excluded candidate, so this does not alter the conclusion) |
| **Justin Frankel** | 1978 [V] | `{{Birth year and age\|1978}}` | 1 | Year only, single Wikipedia source |
| **Zooko Wilcox-O'Hearn** | 1974-05-13 [V] | 1974-05-13 | 1 | Single Wikipedia source |
| **Ian Clarke** | 1977-02-16 [V] | 1977-02-16 | 1 | Single Wikipedia source |
| **Gene Kan** | 1976-09-06 | 1976-09-06 (died 2002-06-29) | 5 | Relatively many lead-section citations, the best among this group |
| **Jason Rohrer** | 1977-11-14 [V] | 1977-11-14 | **11** | Best-cited in this group; moreover he is the **only** candidate who also matches wxWidgets, so his birth year retains relatively good confidence |
| **Hal Finney** | 1956 [V] | Article has no `birth_date` field | 0 | Birth year is not in the body of that article; source must be recorded separately |

**This is not to say everything in the table above is wrong** — rather, it is to state the evidence grade accurately: aside from Rohrer (fairly well-cited) and Gene Kan (multiple citations), these birth years are essentially **single Wikipedia sources**, falling under the self-defined **Grade C** from the previous round, and cannot count as [V] (primary verification).

## 3. Practical Impact on Tier A Ranking

1. **Rohrer's standing is unchanged**: birth year provenance is relatively the best, and wxWidgets matches verbatim.
2. **Hearn drops from "4 out of 4 hard thresholds met" to "3 met + birth year unknown"**: his profile advantages now consist solely of "Ontario UTC-5 + extremely low public exposure + complete WinMX/WPNP P2P network + Frontcode company-grade MSVC/MFC artifacts," with the **generation criterion vacant**. WinMX's release in 2000 and his founding of Tixati in 2009 only show that he was an adult self-taught developer, and cannot establish his birth year.
3. **Falco overtakes Hearn in the "birth year" cell**: in this round, `falco-resume-timeline.md` narrows his birth year down to **≈1970–1971** using three primary timelines (education/career years from his own resume + his own statement of "35 years of programming experience"); although inferred, it is based on **his own self-authored documents** rather than Wikipedia.
4. **Both Tom Pepper's UTC-6 and 1975 birth year become single Wikipedia sources**; he was already a weak candidate with "unreleased source code," and his ranking should no longer be propped up by these two items.

## 4. Recommended Standard Revisions (For Direct Adoption in the Next Round)

```text
Birth Year Evidence Grading (New):
  A: Primary records from government/institution/library/corporate registry, or personal CV/self-authored documents
  B: Contemporaneous media reports of the individual's age, or contemporaneous personal statements
  C: Single Wikipedia/encyclopedia source, without footnotes
  D: Same-name conflation or unknown source → Invalidated

Placements in This Round:
  Jason Rohrer 1977-11-14   B (Wikipedia fairly well-cited, primary source still needed)
  Vincent Falco ≈1970–1971  B (inferred from his own 2017 resume timeline)
  Tom Pepper 1975-08-24     C (Wikipedia without footnotes)
  Ludvig Strigeus 1981      C (Wikipedia without footnotes)
  Zooko 1974-05-13          C
  Ian Clarke 1977-02-16     C
  Justin Frankel 1978       C (year only)
  Kevin Hearn               D (same-name conflation) → Unverified
```

## 5. References

- <https://www.wikidata.org/wiki/Q3492567> (**musician** Kevin Hearn entity; source of P569/P19)
- <https://www.wikidata.org/wiki/Q424901> (Grimsby, Niagara Region, Ontario)
- <https://en.wikipedia.org/wiki/Kevin_Hearn> (short description "Canadian musician (born 1969)")
- <https://en.wikipedia.org/wiki/Tom_Pepper> (Nullsoft programmer; References section is empty)
- <https://en.wikipedia.org/wiki/WinMX> (written in 2000 in Windsor, Ontario)
- <https://www.wikidata.org/wiki/Q2322796> (Tom Pepper entity; P569 reference is only P143)
- Local: `kevin-hearn-verification.md`, `p2p-code-audit-round1.md`, `falco-resume-timeline.md`
