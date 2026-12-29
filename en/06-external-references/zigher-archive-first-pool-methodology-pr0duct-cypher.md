# Zigher Research's Candidate Pool Construction & Adversarial Falsification Methodology (Case Study: Pr0duct Cypher → Mike Ingle)

- **Sources**:
  - `@zectrillionaire` (`big z`) X long-form post (2026-12-24): https://x.com/zectrillionaire/status/2136036567458431140
  - Zigher Research main site (Edition 20.1) and preserved Spanish Edition 04 archive (`/es/`): https://satoshi.zigher.xyz/
  - Related repository summary: [zigher-finding-satoshi-code-summary.md](zigher-finding-satoshi-code-summary.md)
- **Compiled**: 2026-12-29

---

## 1. Core Paradigm: From "Hand-Picked Suspect Lists" to "Archive-First Blind Screening"

Traditional pseudonymous author investigations usually follow a **"guess suspects first → hand-pick a shortlist of 10–30 people → compare one by one"** workflow. That approach suffers from two structural flaws:

1. **Severe prior bias**: If the real author was a relatively obscure developer at the time, they will never make the shortlist.
2. **Genre and small-pool false positives**: Inside a gallery of only a few dozen writers, anyone who happens to share a genre (software manual, academic paper) or domain jargon can easily take a spurious #1 rank.

Zigher Research flips this into a four-stage **"Archive-First Pool Construction → Unbiased Full-Pool Blind Screen → Multi-Layer Adversarial Decoy Falsification"** methodology. Its investigation of the 32-year-old unsolved Cypherpunk pseudonym **Pr0duct Cypher** (author of 1994's *Magic Money* and *PGPTools*) illustrates the complete pipeline.

---

## 2. Four-Layer Candidate Pool Construction & Falsification Pipeline

### Layer 1: Primary Blind-Screening Pool (`7,333` writers → later expanded to `20,798`) — Mechanical All-In Ingestion

1. **Batch-ingest entire historical communities by era and wave**:
   - Rather than picking individual names, the team harvested entire pre-2009 public mailing lists and Usenet newsgroups where the target might have been active. The core historical cryptography base was **Cypherpunks (1992–1998)** and **Metzdowd Cryptography**, later expanded across Waves 1–21 to 323 historical archives spanning software engineering, cryptography, economics, law, mathematics, and systems.
2. **Uniform cleaning and mechanical inclusion threshold**:
   - Strip email headers, quoted replies, signatures, 68-column soft line-wrapping (muting layout weight `V8 = 0`), and cross-document overlaps (**0 shared 8-grams**).
   - Anyone whose cleaned prose meets the word-count threshold (typically a few thousand words for main galleries; `<1,500`-word writers are segmented into a separate Short Lurkers pool) enters the gallery automatically—regardless of fame or prior suspicion.
3. **How Mike Ingle entered the pool**:
   - Mike Ingle was not pre-selected as a suspect. He posted under his real name on the **1993–1996 Cypherpunks mailing list**, leaving **94 emails and 16,375 cleaned words**. As one of the 497 regular writers in the Cypherpunks/Metzdowd historical core, he was automatically part of the **7,333-writer** master pool in use at the time of the blind benchmark.
   - Screening Pr0duct Cypher's 36 RSA-verified posts across the full gallery (with project-specific terminology and shared 8-grams removed) surfaced Mike Ingle at **#1 / 7,333** (recorded on the site as **`Lead margin: +9.84 (historical)`** with 0 shared 8-grams).

---

### Layer 2: Genre-Decoy Control Pool (`574` writers & 8 Same-Era Software Manuals) — Killing Genre False Positives

Hitting #1 is treated as the **starting point for falsification**, not a verdict.

1. **Identify genre confound risk**:
   - Pr0duct Cypher's corpus includes the *Magic Money* software manual. If most writers in the gallery only wrote casual emails, a stylometry engine might falsely match "manual-to-manual" rather than author-to-author.
2. **Construct manual-only and decoy-injected galleries**:
   - The team first restricted comparisons to software manuals alone (Ingle still ranked **#1 / 574**).
   - Crucially, as preserved in the `/es/` Edition 04 archive, they **deliberately injected 8 third-party 1990s software manuals as decoys** into the historical gallery.
3. **Honest audit of weaknesses before upgrading**:
   - Adding those 8 decoy manuals dropped the early `v17b` model's lead margin to **`3.333`** (below the `4.062` exploratory threshold) and exposed an independence flaw: the *Magic Money* manual partially copies text from the launch email.
   - Consequently, Edition 04 kept Pr0duct Cypher under **Unresolved (`Sin resolver`)**. Even in Edition 20.1, `#explore` → `12 / Mini Satoshi bounties` still keeps an open community task: *"Find a separately written release note or reply that does not copy the manual or launch email."*

---

### Layer 3: 25-Year Cross-Decade Stress-Test Pool (`507` writers) — Severing Era & Topic Overlap

To rule out 1994 shared-list vocabulary or era artifacts:

1. **Purge all contemporaneous writings**: Starting from the ~497-writer historical core, **all of Mike Ingle's 1994 Cypherpunks posts were removed**.
2. **Substitute writings from 25 years later + unrelated decoys**: The team inserted Ingle's **2015–2024** writings (such as *ConfidantMail* documentation and public posts) alongside unrelated software manuals as decoys, forming a **507-writer** stress-test pool.
3. **Result**: Even across a 25-year gap with zero 1994 overlap, Ingle still ranked **#1 / 507**, demonstrating that the authorship signal was not merely a 1994 topic artifact.

---

### Layer 4: Cross-Modal Source-Code Pool, Same-Archive Negative Controls & Historical Timeline

The final upgrade into `Controls · 8` as **`High-confidence match (unadmitted)`** relied on two independent, orthogonal lines of evidence:

1. **Historical open-source C/C++ pool + same-archive negative control**:
   - The team assembled historical pre-2009 encryption/systems C/C++ repositories (including Mike Ingle's *SecureDrive* / `CryptDisk 1994`) and ran blind code-formatting attribution on *Magic Money*'s C source code.
   - **Critical negative control**: *Magic Money*'s release archive bundled third-party PGP source files—the engine ranked **SecureDrive #1** while correctly rejecting the bundled third-party PGP files.
2. **Historical behavioral & silence-window correlation**:
   - Weeks before Pr0duct Cypher's release, Ingle publicly described building both a PGP toolkit and blind-signature digital cash.
   - During *Magic Money*'s launch, Ingle went silent for **8.78 days** while Pr0duct Cypher posted 15 debugging replies ($p = 0.0042$).
   - Pr0duct Cypher also casually told Hal Finney, `"(I use SecureDrive)."`.
3. **Epistemic discipline**: Because neither identity has publicly confirmed the link, Zigher explicitly classifies it as a high-confidence forensic attribution subject to independent verification—not an admitted fact.

---

## 3. Hard Preconditions & Takeaways for Our Satoshi Investigation

### 1. Why This Pool Strategy Caught Pr0duct Cypher but Abstains on Satoshi

The Archive-First methodology depends on one non-negotiable precondition:

> **The true author must have left sufficient natural public prose or open-source code inside the harvested public archives under another name or real identity.**

- **Pr0duct Cypher satisfies this precondition**: Mike Ingle wrote 16,375 words under his own name on the exact same 1993–1996 Cypherpunks list and published *SecureDrive* code plus later project docs.
- **Satoshi Nakamoto likely does not**: Scaling the exact same archive-first engine to 21 waves, 323 archives, **20,798 pre-2009 writers, and 305 C/C++ codebases** produces universal **ABSTAIN**. Consistent with our synthesis in [satoshi-confidence-synthesis-and-pool-estimation.md](../01-profile-and-synthesis/satoshi-confidence-synthesis-and-pool-estimation.md), this points to three possibilities:
  1. Satoshi's pre-2008 code was closed-source commercial/internal work and he only lurked silently on public lists;
  2. His public footprint falls into surviving archive gaps (especially **1999–2003** cypherpunks / hashcash / early `p2p-hackers`);
  3. Satoshi actively compartmentalized or camouflaged his writing and coding style.

### 2. Actionable Lessons for This Repository

1. **Prioritize closing archive gaps over re-ranking tiny suspect lists**: Recovering missing **1999–2003** mailing-list archives and early Windows P2P/crypto community corpora matters far more than tweaking weights on small hand-picked candidate tables.
2. **Mandate genre/framework decoy injection & 0-shared-8-gram scrubbing**: Any future screening under `04-pre2008-oss-and-stylometry/` should enforce (a) 0-shared-8-gram scrubbing, (b) same-era genre/framework decoy injection (e.g., extra formal specs or Windows MFC apps), and (c) cross-era / cross-project re-testing with contemporaneous material removed.
3. **Treat every `#1` rank as a falsification target, never a conclusion**: Assume a top hit is a genre, framework, or topic confound until it survives decoy injection, cross-decade holdout, cross-modal code verification, and independent historical timeline checks.
