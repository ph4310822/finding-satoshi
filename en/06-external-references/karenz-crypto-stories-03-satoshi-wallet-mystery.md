# Crypto Story Time ③ | The Mystery of Satoshi Nakamoto's Wallets: Are the Million Bitcoins Really His?

- **Author**: KarenZ, Foresight News
- **Published**: 2026-12-09 10:48
- **Original Link**: https://foresightnews.pro/article/detail/102241
- **Archived Date**: 2026-12-29

---

Opening up emails and records from 17 years ago to search for the addresses Satoshi Nakamoto used.

Written by: KarenZ, Foresight News

> **Editor's Note**: The history of the crypto world is hidden in code, emails, on-chain records, and the accounts of those who lived through it. Following these clues, Foresight News' column "Crypto Story Time" tells the stories of people and events, while questioning how much evidence actually supports widely circulated claims.
>
> In the third issue, we open up emails and records from 17 years ago to search for the addresses Satoshi Nakamoto used. From a handful of test transfers between developers to the Patoshi list spanning tens of thousands of blocks, which associations are corroborated by records from the people involved, and which still rely on statistical inference? And why have addresses labeled "Satoshi Nakamoto" come under renewed scrutiny after old coins were moved?

Recently, concerns over quantum computing risks have continued to intensify, accompanied by a sharp drop in Bitcoin's price. At the same time, a batch of early Bitcoin mining rewards that had lain dormant for nearly 17 years were transferred one after another.

These bitcoins, mined in 2009, naturally invite speculation. Even more so because the blocks corresponding to several of those rewards were included in the Patoshi list, and the associated addresses were labeled "Satoshi Nakamoto" at the time.

As a result, an alarming new question emerged in discussions about quantum risk: Have even Satoshi Nakamoto's coins started to move?

In reality, however, how many addresses did Satoshi Nakamoto actually use? And with what degree of certainty do the bitcoins attributed to him actually belong to him? To this day, there is still no complete, definitive answer.

The clues are hidden across several different types of evidence: some people kept email correspondence, while others publicly shared their experiences receiving coins. Still others traced the footprints left by early mining and compiled the Patoshi list covering over 20,000 blocks, which became the primary basis for the speculation that "Satoshi Nakamoto holds roughly one million bitcoins."

From a few documented transfers to the legendary one million bitcoins, how was the evidence extended step by step? And just how far can we actually verify it?

## The Genesis Address: That Unspendable 50 BTC

Let's start from the very beginning of Bitcoin. The address corresponding to the Genesis block is: `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa`.

Strictly speaking, the reward output of the Genesis block uses the P2PK (Pay-to-Public-Key) format, in which the recipient's public key is recorded directly in the transaction script. The address string above is the address representation derived from that public key.

The amount of this reward is 50 BTC. This is because Bitcoin originally specified a block subsidy of 50 BTC per block, halving every 210,000 blocks. Miners claim the subsidy—along with the transaction fees included in that block—through the first transaction in a block, the coinbase transaction. This also explains why 50 BTC appears repeatedly in early mining records.

However, the Genesis block is an exception: its 50 BTC reward was never added to the set of spendable outputs. Even if one possesses the corresponding private key, this reward cannot be spent under current rules.

Bitcoins later sent by others to the address above belong to separate transaction outputs and must be viewed separately from the original 50 BTC.

To find historical records of Satoshi Nakamoto actually sending and receiving bitcoins, we still need to look through several early test transfers.

## Two Test Transfers That Left Satoshi Nakamoto's Historical Footprints

The story begins in the era when Bitcoin still needed people to help test it.

In 2009, Bitcoin was still a piece of software that required developers to help one another test it and report bugs.

One of the first people to join the testing was programmer and cryptographer Hal Finney. An early participant in the cypherpunk movement, he worked on the development of PGP encryption software and, before Bitcoin was born, built the "Reusable Proofs of Work" (RPOW) system to explore ways of implementing digital cash. In 2014, Finney passed away from ALS at the age of 58.

Finney recalled in 2013 that shortly after Satoshi Nakamoto released the software, he downloaded and ran it, mined more than 70 blocks, and became the recipient of the first Bitcoin transaction (receiving 10 bitcoins sent by Satoshi). Over the next few days, their email correspondence consisted mainly of him reporting issues and Satoshi Nakamoto fixing them.

This recollection matches the ledger.

On January 12, 2009, a transaction recorded in Block 170 spent the 50 BTC reward generated in Block 9: 10 BTC was sent to Finney, and 40 BTC was returned as change to the sender's corresponding public key. The sender's commonly displayed address representation in block explorers is: `12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S`.

Another early participant, Dustin Trammell, also left similar clues.

Emails he made public show that after fixing software bugs, Satoshi Nakamoto asked him for his IP address in order to send some coins over. Early clients supported contacting the recipient via IP, after which the recipient's wallet would provide the actual receiving information.

Trammell received 25 BTC. On-chain records show that these funds came from the 50 BTC reward of Block 286, with the other 25 BTC returned as change to the sender, corresponding to the sending address: `1Jhk2DHosaaZx1E4CbnTGcKM7FC88YHYv9`.

Even more remarkably, Trammell not only recounted the history, but also published the emails, transaction IDs, and a message signature for his own receiving address for public verification.

What makes these two links solid is that beyond the ledger, there are records left by the participants themselves. Coins simply being old only proves their age; it is the fact that the payments align with the participants' accounts that establishes a concrete connection to Satoshi Nakamoto.

## Two Round-Trip Tests That Left Satoshi Nakamoto's Receiving Addresses

If the first two payments showed us where Satoshi Nakamoto sent bitcoins from, then another two sets of correspondence directly left behind receiving addresses he gave to others.

The first clue comes from Mike Hearn.

Mike Hearn was an early Bitcoin user and developer who worked at Google for about eight years as a senior software engineer and tech lead on projects including Maps, Gmail anti-spam, and account security.

He began corresponding with Satoshi Nakamoto by email in 2009, and in 2011 released bitcoinj, an open-source software library written in Java that he developed to help developers build Bitcoin wallets and applications.

In 2014, Hearn left Google to work on Bitcoin development full-time and later helped push the Bitcoin XT scaling proposal. In 2016, amid the scaling debate, he announced his departure from Bitcoin development, stating that he believed the Bitcoin experiment had failed and that he had sold his bitcoins. He also worked at enterprise blockchain firm R3 as lead platform engineer, leading the development of the Corda project.

However, the clues we are looking for are hidden in his earlier emails.

In April 2009, Hearn asked Satoshi Nakamoto a question very much of its time: he had mined some coins, but there was hardly anyone around to test transfers with—what should he do?

Satoshi Nakamoto offered a solution: send some coins to me, and I will send back the same amount plus 50 more. He also provided an address directly in the email: `1PhUXucRd8FzQved2KGK3g1eKfTHPGjgFu`.

Hearn then reported that he had sent 32.51 BTC; Satoshi Nakamoto replied that he had returned the 32.51 BTC and sent an additional 50 BTC. Hearn sent the 50 BTC back, and Satoshi Nakamoto confirmed receipt. A single development test thus left a record of correspondence with exact amounts confirmed by both sides.

Among these, the 32.51 BTC transfer from the address above to the address Hearn provided in his email also has a corresponding on-chain transaction, recorded in Block 11,408.

A similar story also took place with British lawyer Nicholas Bohm. His email correspondence with Satoshi Nakamoto was later disclosed as evidence in the COPA/Wright litigation. In his witness statement, Bohm explained that these emails were exported directly from his own email client.

On February 1, 2009, Bohm confirmed by email that he had received 100 BTC sent by Satoshi Nakamoto. The corresponding transaction was recorded in Block 2,616 and spent two rewards from Blocks 2,459 and 2,485, each of exactly 50 BTC. As a result, the public keys corresponding to those two original rewards also gained cross-corroboration from both emails and actual payments.

Two days later, Bohm proposed making a payment to Satoshi Nakamoto to see how the software handled amounts that were not 50 BTC or an integer multiple of it. Satoshi Nakamoto provided the address `1GtkM4wviwohP192tec9g83hd9X5qtbk9j`, and said he would add an extra 0.01 BTC when sending it back.

On-chain records show that Bohm paid 19 BTC; subsequently, a payment of 19.01 BTC was sent back to his address. Bohm also emailed that evening to confirm that the money had been returned promptly. The address actually spent in the refund was `18jANvQ6AuVGJnea4EhmXiAf6bHR5qKjPB`.

## Patoshi: How Were the Million Bitcoins Estimated?

Those few test transfers left behind concrete evidence of specific payments. The widely circulated speculation that "Satoshi Nakamoto owns around one million bitcoins," by contrast, stems primarily from the analysis of early mining traces.

In 2013, researcher Sergio Demian Lerner began publishing analyses on this topic. He discovered that while miners could continually rotate their receiving public keys, the way mining software operated could leave recognizable links across different blocks.

Understanding this requires grasping a technical detail first. At the core of Bitcoin mining is continuously adjusting the data of a candidate block and computing hashes to find a result that meets the network's difficulty target. In addition to adjusting the nonce in the block header, miners can modify the ExtraNonce—an additional counter value in the block reward transaction (coinbase)—to alter the data being hashed and expand the search space.

Early clients did not reset this counter value to zero after mining each new block; therefore, multiple blocks produced by the same mining process could leave a record of continuously increasing counter values. Plotting these values against block height or time causes certain points to align into diagonal slopes, while the points where the counter begins increasing anew may reflect restarts of the mining process.

In 2013, by analyzing the ExtraNonce in early blocks, Lerner identified a set of trajectories whose slope and continuity differed markedly from those of other miners, and inferred that they came primarily from the same mining entity.

According to his recollection in a 2019 article, by the end of 2013 he had also discovered another characteristic: the least significant byte of the nonce in this group of blocks was concentrated within a specific range.

In his 2019 article, Lerner referred to this miner as Patoshi and placed particular emphasis on supplementing his case with an argument based on block timestamps. Because block timestamps are affected by the miner's computer clock and how the software handles them, the time recorded in a subsequent block can sometimes be earlier than that of the preceding block. Across the first 50,000 blocks he examined, this kind of "time inversion" occurred 694 times in total, yet not once between two adjacent Patoshi blocks.

Lerner interpreted this result as indicating that these blocks likely shared the same clock source and a single mining program governing block template generation. Combined with an improved trajectory-identification algorithm, he estimated that approximately 22,000 blocks originated from this entity, corresponding to roughly 1.1 million BTC in mining rewards.

However, Lerner's article focused on demonstrating the common origin of this batch of blocks. Regarding the identity link between Patoshi and Satoshi Nakamoto, Lerner stated at the end that relevant evidence existed, but did not elaborate further. Therefore, roughly 1.1 million BTC should be described as his estimate of historical mining rewards attributed to Patoshi, rather than being treated directly as confirmed current holdings of Satoshi Nakamoto.

The link between block 9 and Finney's experience receiving coins provided a crucial anchor for the idea that "this miner may be Satoshi Nakamoto." Even so, extrapolating from a single block that matches a participant's records to the entire set of blocks still relies on classification methodology.

When BitMEX Research reviewed this in 2018, it argued that the evidence for a single dominant miner was not as solid as commonly portrayed, estimating the dominant miner's 2009 total at roughly 600,000 to 700,000 BTC. Different studies also differ somewhat in their methodologies and scope of coverage.

In February 2025, Arkham announced the addition of roughly 22,000 addresses to its "Satoshi Nakamoto" entity, with the announcement listing a combined balance of 1,096,354 BTC based specifically on the Patoshi pattern.

## Does Being Listed Under Patoshi Mean It Necessarily Belongs to Satoshi Nakamoto?

On December 5, 2026, the 50 BTC reward generated by block 30,178 was spent. Because this block had previously been included on the Patoshi candidate list and the associated address was also labeled "Satoshi Nakamoto" by Arkham at the time, it quickly sparked that familiar speculation: Is Satoshi Nakamoto back?

However, researchers challenged this attribution.

Kairos Research stated that it should belong to another early miner it had been tracking. The block had already been included in a list of candidate rewards previously published by Kairos, and the format of the subsequent transfer also matched that of other transfers from this batch of rewards.

Kairos also found that the recently transferred rewards fell along the same ExtraNonce trajectory as rewards this miner had consolidated in 2010, and that the nonce distribution across the entire set of blocks did not exhibit typical Patoshi characteristics. On this basis, it distinguished this miner from Patoshi.

A similar dispute arose again over block 30,250.

At 03:05 Beijing Time on December 8, the transaction spending that block's mining reward was confirmed on-chain. This block had likewise been included on the Patoshi candidate list.

Before the transaction was confirmed, mononaut, a developer of the Bitcoin block explorer mempool, posted an assessment suggesting a misattribution. He shared a chart with block height on the horizontal axis and ExtraNonce on the vertical axis: a teal trajectory represented Patoshi, an orange trajectory corresponded to another early miner who had recently been transferring rewards, and block 30,250 happened to sit right at the intersection of the two trajectories.

mononaut argued that, given the broader recent transfer behavior of this batch of rewards, assigning it to the orange trajectory makes more sense than classifying it in isolation as a Patoshi block.

This chart visually illustrates how misidentifications happen: a single point can lie on one trajectory while also happening to sit right where two trajectories cross. Determining who it belongs to also requires examining surrounding blocks, other mining characteristics, and subsequent spending behavior.

However, mononaut's analysis also underwent a correction. He initially identified the miner behind the orange trajectory as ArtForz, but later retracted that attribution, stating that after further investigation, he found no evidence supporting it and had found counterevidence.

Being "previously included on the Patoshi candidate list" and being "judged a misattribution after further research" are not mutually exclusive.

Lerner himself acknowledged that the probability of attribution varies across blocks and that the trajectory-identification algorithm can produce both false positives and false negatives; for blocks that are difficult to classify, the algorithm also takes into account whether the reward remains unspent.

This means that "most of the coins on the list haven't moved" cannot be treated entirely as proof independent of the classification methodology—because the fact that they "haven't moved" may itself have factored into how the list was constructed. While this does not automatically invalidate the body of research as a whole, it reminds us not to present statistical correlation as address-by-address identity verification.

Combined with the timing of heightened discussion around quantum risks and the way funds were migrated from P2PK to P2WSH, guarding against quantum risk offers a well-supported explanation for this wave of transfers.

Kairos found that these transactions moved P2PK rewards—which directly expose public keys—into new P2WSH outputs. The latter expose only the hash of the script until spent. This migration pattern aligns with the rationale of reducing long-term public-key exposure and preparing ahead for future risks.

The clearest part of the on-chain footprint left by Satoshi Nakamoto consists of a handful of test transfers that can be corroborated with emails and participants' records; broader speculation about address attribution, meanwhile, relies mainly on analyzing and inferring early mining traces via the Patoshi pattern.

Interestingly, the "spare change" casually used for testing back then has instead become the most concrete evidence we have today when trying to identify this anonymous creator.

---

## Original Reference Links

- https://bitcointalk.org/index.php?topic=155054.0
- https://blog.dustintrammell.com/block-286-and-satoshis-coins/
- https://plan99.net/~mike/
- https://plan99.net/~mike/satoshi-emails/thread4.html
- https://blog.plan99.net/the-resolution-of-the-bitcoin-experiment-dabb30201f7
- https://plan99.net/~mike/satoshi-emails/thread1.html
- https://raw.githubusercontent.com/bitcoin/bitcoin/v29.0/src/kernel/chainparams.cpp
- https://help.blockstream.com/education/glossary/genesis-block
- https://bitslog.com/2013/04/17/the-well-deserved-fortune-of-satoshi-nakamoto/
- https://developer.bitcoin.org/reference/block_chain.html#block-headers
- https://bitslog.com/2019/04/16/the-return-of-the-deniers-and-the-revenge-of-patoshi/
- https://www.bitmex.com/en/blog/satoshis-1-million-bitcoin
- https://arkm.com/announcements/update-100-billion-in-satoshi-nakamotos-holdings-now-on-arkham
- https://x.com/Kairos_Res/status/2129218855771742383
- https://eth.loan/pdfs/20090203-Bitcoin-155600.pdf
- https://eth.loan/pdfs/20090203-Re_All%27s%20well-148664.pdf
- https://eth.loan/pdfs/20090201-Re_Another%20crash-130495%2875057001.1%29.pdf
