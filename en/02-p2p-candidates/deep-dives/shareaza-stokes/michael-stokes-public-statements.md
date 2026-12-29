# Investigation of Michael Stokes's Public Statements

**Investigation Date**: Based on public archives visible in 2026
**Question**: The code scoring table ranks Stokes first at 11/12—what has he said publicly himself? Has he ever taken a stance on Bitcoin/Satoshi?

---

## 0. One-Sentence Conclusion

Stokes has **never made any public statement regarding Bitcoin or Satoshi Nakamoto** (no admission, no denial, no record of media interviews). Almost all of his extant, verifiable first-person public statements are concentrated in **2002–2005 and concern only P2P / Shareaza / Mercora**; after leaving Mercora in November 2005, his public digital footprint drops to virtually zero. Therefore, the conclusion that he ranks "first in code fingerprinting" currently has **no first-person text samples from him available for cross-validation**.

---

## 1. Extant Verifiable First-Person Public Statements (Chronological)

### ① 2002-12-20 Slyck / mp3newswire Interview — The Only Long-Form First-Person Text

- Interviewer: Thomas Mennecke (Slyck.com, also cross-posted on mp3newswire.net)
- Archive: https://web.archive.org/web/20091005095058/https://slyck.com/story308_shareaza_interview
- Volume: **Approximately 13,900 characters in answers attributed to "Shareaza"**, the largest body of text written by Stokes himself that I found
- Context: At the height of the Gnutella2 controversy, with LimeWire / BearShare / XoloX jointly opposing him

His own verbatim words (directly quotable):

> "I think the potential everyone sees in the Gnutella network stems from the hope that it will become the ideal peer to peer system - an open system truly created and supported by the community that uses it, rather than an opportunistic company out to make a few advertising bucks at the expense of its users."

> "Gnutella should not be a prisoner of its past."

> "As for getting some early beta testing done before opening things up for discussion, **I stand by that completely**." (in response to "Why didn't you consult the GDF first?")

> "**No truth at all.**" (in response to "Did Gnutella2 copy LimeWire's GUESS proposal?")

> "The highest Gnutella2 node capacity I've seen so far is about 200,000 nodes and growing… That would equate to somewhere between 60,000 and 100,000 actual unique users online."

> "The Gnutella2 protocol is intended (and designed) to be an open, commonly extensible architecture for developing peer to peer applications."

Content-wise, everything he discussed concerned protocol architecture (the four-layer architecture, dual UDP+TCP transport, QHT, tigertree URN), technical criticisms of Gnutella1, and his outlook on the future of P2P ("The era of one network or brand dominating the scene is over"). **Not a single word touches on cryptography, digital currency, anonymity, or cypherpunks.**

### ② 2002-11 gnutella2.com Launch Copy (Technical Promotional Text Written by Him)

- Archive: https://web.archive.org/web/20021120155030/http://www.gnutella2.com/ ("OPENING SOON" page)
- Approximately 2,500 characters explaining G2's four-layer design point by point: "Packets are compact binary trees of named data items…", "The Gnutella Addressing System (GAS)…"
- Likewise purely technical promotional prose, with no cryptography/currency topics.

### ③ 2002–2003 Gnutella Developer Forum (GDF) Emails — Now Lost

- GDF was hosted on **Yahoo Groups** and served as his primary venue for communicating with the Gnutella developer community at the time (whowrotebitcoin also lists GDF as a "critical gap").
- Yahoo Groups **shut down in 2020**, making public archives essentially unavailable.
- This is the only corpus large enough for length-matched linguistic fingerprint comparison against Satoshi's Bitcointalk posts. **Currently unobtainable.**

### ④ 2005-04-19 Quote as CTO in Mercora Press Release

- Source: https://www.webwire.com/ViewPressRel.asp?aId=2255 (Mercora IM Radio 3.0 release announcement)
- Attribution: "Michael Stokes, chief technology officer, Mercora"

> "Mercora IM Radio 3.0 represents the culmination of a long and intense development cycle for us… The technologies that we have developed make IM Radio one of the most compelling and legal alternatives to music sharing on the Internet and represents a seminal shift in the concept we have come to know as radio"

Note: This is a **press release**; the wording was very likely drafted by PR, and attribution does not equal personal authorship — its value as a linguistic fingerprint sample is very low.

### ⑤ Comments and Copy in Shareaza Source Code (Released Under GPL on 2004-06-01)

- Shareaza 1.x was closed-source; **2.0.0.0 was the last version developed by him personally**, released under GPLv2 on June 1, 2004 (both the Shareaza Wiki and FAQ confirm that "he developed all versions up to 2.0.0.0, then open-sourced it and handed it off").
- Therefore, the source code comments in 2.0 are directly verifiable text written by him; code after 2.0 comes from the volunteer team.

---

## 2. What Is **Absent** from His Statements (Equally Important)

| Topic | Any Public Statement? |
|---|---|
| Bitcoin / Satoshi Nakamoto | **None whatsoever** (no record of any response even after the April 2026 NYT article and whowrotebitcoin) |
| Cryptography / Digital Cash / Anonymity Tech | None |
| 2007-12 shareaza.com domain hijacking incident | None (the volunteer team and TorrentFreak spoke out instead) |
| 2004 open-sourcing decision | No verifiable public statement; only the fact is recorded in the Wiki/FAQ |
| After 2005-11 | Public digital footprint is near zero (whowrotebitcoin's own timeline also marks this as "COMPLETELY DARK, Late 2005 – Jan 2008") |

---

## 3. Public Statements by Others "About Him" (Third-Party, Not His Own Words)

- **BearShare / LimeWire side (2002-12 to 2003-02, Slyck/mp3newswire series)**: Accused him of "stealing" the Gnutella2 name, keeping the protocol closed-source, and engaging in hostile marketing; LimeWire outright called it "MP / Mike's Protocol" and stated that "Gnutella2 is not Gnutella." → These are hostile statements from **competitors**, and the LimeWire camp happens to be the former employer of the whowrotebitcoin site owner (see §5).
- **Slashdot 2002-12-22 comment (user patchmaster, who followed the GDF mailing list at the time)**: Spoke up fairly in his defense — "Mike Stokes has never posted anything on the_gdf that wasn't reasoned, professional, and intended to foster cooperation in implementing what he sees as a better protocol. The attitude and hostility in the_gdf came entirely from elsewhere."
  - https://news.slashdot.org/story/02/12/22/058249/the-gnutella-war-free-vs-commercial
- **Shareaza Wiki (community-written, 2010 version)**: "Mike currently resides in Australia, where he is employed and also does many side-jobs…"; and calls Gnutella2 "most probably his greatest achievement".
  - https://shareaza.sourceforge.net/w/index.php?title=Mike&action=raw
- **Robert Graham (security researcher, professional C/C++ programmer)**: After reviewing the networking code of Shareaza/2.0 and Bitcoin/0.1 — "There is no chance this could've been the same programmer." (Quoted on whowrotebitcoin's page to explain why "Stokes himself probably isn't," while "someone more junior in the same ecosystem might be")

---

## 4. What Can Be Concluded from Comparing These Texts Against Satoshi's "Linguistic Fingerprint"

Key features on Satoshi's side (the NYT/Cafiero funnel): double spaces after sentences, British spelling, its/it's confusion, hyphenation errors.

Observations from the Stokes sample (2002 interview + 2005 quote + gnutella2 copy):

| Feature | Behavior in Stokes Sample | Implications for Satoshi-Side Markers |
|---|---|---|
| its / it's | All 22 instances **completely correct** | **Inconsistent** with "Satoshi frequently confuses its/it's" |
| Hyphenation | "peer to peer" unhyphenated in 11/11 instances; "out of date" also unhyphenated | Satoshi writes "peer-to-peer"; **direction is inconsistent** |
| Dashes | Uses space-padded hyphens ` - ` (12 instances), no em dashes | Common old-school email style; non-diagnostic |
| Contractions | Frequent: don't / it's / I've / they're / won't | **Consistent** with Satoshi's colloquial Bitcointalk style (though too common to be diagnostic) |
| Spelling variants | behaviours, maximise (British) **mixed with** realized (American) | **Partially consistent** with "Satoshi's British spelling"; consistent with his Australian/British background |
| Double spaces after sentences | **Indeterminate** — HTML collapses consecutive spaces into one | Yet this is precisely one of the highest-weighted features in the NYT funnel |

**Assessment**: The sample size is roughly 15,000 characters, consisting of an "email interview + press release," and the interview portion cannot be tested for the most discriminative double-space feature. **Using this batch of texts for linguistic fingerprint comparison has no statistical significance.** The only source that could fill this gap remains the GDF/Yahoo Groups archive.

---

## 5. Three Hard Constraints on the "Stokes = Satoshi" Hypothesis Itself

1. **The 11/12 score may not be entirely "his" fingerprint.** The Stokes column on whowrotebitcoin lists "Era Code: Shareaza (2002–2017)", yet everything after Shareaza 2.0 represents 13 years of code from a volunteer team. The site does not specify which revision was analyzed (only the quoted Graham comment mentions Shareaza/2.0). An independent study by BTCTKVR (*Who Are the Unusual Suspects Who Code Like Satoshi?*) examining Shareaza 2.3.1 concluded precisely: "It's a team. Shareaza had many contributors over the years, so whatever it measures is a house style, not a person's handwriting." It further notes that Shareaza uses `BOOL bFoo` 1,839 times vs. `fFoo` 12 times — the opposite of Satoshi's `f`-prefix boolean convention; spaces inside parentheses and 94% tabs also run counter to Satoshi.
   - https://bitcoin-takeover.com/satoshi-code-lookalikes/
2. **Timeline and timezone mismatch.** According to the same site's own timeline: Stokes was in Australia in 2008-2010 (Shareaza Wiki "resides in Australia", ASIC/ABR records, Shareaza Pty Ltd registered in Perth) → matching Satoshi's posting schedule would require consistently keeping 0–9 AM AEST hours over a long period. The site itself writes: "The timeline weakens the Stokes case."
3. **Technical skill mismatch.** Robert Graham's conclusion (see above): Shareaza's networking code is far stronger than Satoshi's networking code — not the same person.

One additional piece of information **readers should be aware of**: in "Who Am I", the owner of whowrotebitcoin identifies himself as **Adam Fisk, former lead engineer at LimeWire** — the very party (LimeWire) that publicly clashed with Stokes in 2002. He states that his research path began with suspecting Adam Back (based on British English and linguistic evidence), and only turned to code-style searching after Jed McCaleb pointed out code differences. This relationship does not necessarily constitute bias (his final conclusion is that "Stokes himself probably isn't either"), but it is relevant context.

---

## 6. Conclusion & What Is Still Missing

- **Current state of Stokes's public statements: only three or four documents from 2002–2005 purely on P2P topics, not a single sentence on Bitcoin/cryptography, and virtually zero statements in the 20 years since.** He neither provides evidence for a "textual fingerprint" nor has he ever issued a denial.
- To make genuine progress, only three paths remain:
  1. **GDF / Yahoo Groups archives** (Internet Archive, private backups from former members) — the only thing capable of filling the length-matched text gap;
  2. **Shareaza 1.x (closed-source era) source code or binaries** — the only code sample 100% authored by him;
  3. **Locating him in person** — though currently no digital footprint of his after 2010 can be found through public channels.
