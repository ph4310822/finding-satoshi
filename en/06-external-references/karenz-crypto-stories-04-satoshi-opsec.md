# Crypto Stories ④ | Satoshi Nakamoto, Master of Internet Counter-Surveillance?

- **Author**: KarenZ, Foresight News (X: `siri.eth | KarenZ` / `@KarenZh30739159`)
- **Published**: 2026-12-28 20:27
- **Original Link**: https://x.com/KarenZh30739159/status/2137525764543467536
- **X Article Link**: https://x.com/KarenZh30739159/article/2137525764543467536
- **Archived**: 2026-12-29

---

Just how strong were Satoshi Nakamoto's counter-surveillance capabilities?

By KarenZ, Foresight News

> **Editor's Note**: The history of the crypto world is hidden in code, emails, on-chain records, and the accounts of those who lived through it. Foresight News's column "Crypto Stories" follows these clues to tell the stories of people and events, while questioning how much evidence actually supports widely circulated claims.
>
> In this fourth installment, we look at Satoshi Nakamoto's counter-surveillance capabilities. From the hidden digital fingerprint inside the Bitcoin whitepaper PDF, to a domain registration fee whose payer remains unknown to this day, to an intriguing birthday, for 18 years people have combed through virtually every digital footprint Satoshi left behind. Why do we know more and more about him, yet still have no idea who he is?

To find Satoshi Nakamoto, people have studied his sleep-wake schedule, English spelling, punctuation, and programming habits—even digging up photos of early Bitcoin developer Hal Finney running a long-distance race in 2009 in an effort to prove he was not Satoshi.

Now, this decade-plus internet manhunt has seen a new development.

People have finally learned the temporary folder Satoshi Nakamoto used when exporting the Bitcoin whitepaper: `D:\tmp`.

No username, no real name—not even a folder name worth investigating further.

On December 26, Coinbase executive Conor Grogan disclosed that his team had successfully recovered the hidden digital fingerprints of three early Bitcoin whitepaper PDF files. Unfortunately, this digital forensics study ultimately ruled out yet another lead that might have uncovered Satoshi Nakamoto's identity.

In fact, similar stories have played out many times over the past 18 years. Whenever people think they have gotten one step closer to Satoshi's true identity and follow the trail, they often find nothing ahead but another dead end.

So, just how strong were Satoshi Nakamoto's counter-surveillance skills?

## One Whitepaper, Three Versions, One Temporary Directory

This investigation surrounding the Bitcoin whitepaper dates back at least to 2014.

On June 19 of that year, Sergio Demian Lerner, known for his research into Satoshi Nakamoto's early mining activity, published an article on his personal blog Bitslog with a darkly humorous title—"How you will not uncover Satoshi."

Lerner discovered that the Bitcoin whitepaper was created with OpenOffice.org 2.4 Writer. Although the PDF metadata contained no author information, it preserved the file creation timestamp, time zone, and a hidden identifier (Document ID) that is not normally displayed in the document properties window.

What truly interested him was that OpenOffice factored information such as the file path into the computation when generating this identifier. Under Windows XP's default configuration, the temporary file path typically included the currently logged-in username.

This meant that even if Satoshi had not left his real name in the document properties, his computer might have inadvertently leaked his identity for him.

However, Lerner was not optimistic at the time. He believed Satoshi had likely anticipated the risk of the software leaking personal information and had placed the files in a directory that contained no personal details.

12 years later, Conor Grogan's research produced a finding consistent with that conjecture.

The study examined three copies of the Bitcoin whitepaper generated at different times; the temporary file paths used when exporting them were:

- Early draft of the whitepaper (October 3, 2008): `file:///d:/tmp/svi9d.tmp/svial.tmp`
- COPA litigation exhibit NB1 (November 11, 2008): `file:///d:/tmp/svnpe.tmp/sv55.tmp`
- Current Bitcoin.org version (March 24, 2009): `file:///d:/tmp/sv32m.tmp/sv33g.tmp`

Source: Conor Grogan

Spanning nearly half a year, the three files all had their 128-bit hidden identifiers fully matched; all temporary file paths pointed to the exact same directory containing no username, and none of the three files' document information dictionaries contained an Author field.

Even more intriguing, the three files recorded different time zone offsets: UTC-7, UTC-8, and UTC-6, respectively.

Of course, Grogan also emphasized that using `D:\tmp` might simply have been a long-standing developer habit. Existing evidence cannot determine Satoshi's true intent in using that directory, nor even confirm whether the three PDFs were exported from the same computer.

Yet whether by deliberate design or professional habit, Satoshi Nakamoto evaded a digital forensics investigation coming more than a decade later.

## Before Bitcoin Was Born, Who Paid for bitcoin.org?

On August 18, 2008—74 days before the Bitcoin whitepaper was publicly released—bitcoin.org was officially registered.

At that time, the Bitcoin network had not yet launched. So where did the money to buy this domain come from, and what payment method was used?

According to the official Bitcoin.org website, the domain was originally registered and owned by Bitcoin's two earliest developers, Satoshi Nakamoto and Martti Malmi. Malmi himself stated in a 2014 interview with Business Insider that "Bitcoin.org was originally created by Satoshi Nakamoto."

However, neither disclosed who paid the initial domain registration fee.

As early as April 16, 2011, someone on the BitcoinTalk forum was already trying to track down Satoshi Nakamoto through the domain registration records: "Who really bought bitcoin.org?"

According to the WHOIS lookup results posted by a user at the time, the registrar for bitcoin.org was eNom, and the registrant organization was Anonymousspeech LLC, located in Nakano-ku, Tokyo, Japan.

From the registrant, to the administrative contact, to the technical contact, all three fields listed the exact same name—`ANONYMOUSSPEECH ANONYMOUSSPEECH`. Nowhere in the entire public registration record did the name Satoshi Nakamoto even appear.

Source: https://bitcointalk.org/index.php?topic=5951.msg87599

AnonymousSpeech was a company offering services such as anonymous email and domain registration. Martti Malmi revealed in his 2014 interview with Business Insider that AnonymousSpeech was one of the few domain providers at the time that did not require customers to submit personal details; users simply created an account and could even pay by mailing cash.

Even today, via Archive, we can still find the company's payment page from June 24, 2008—just 55 days before bitcoin.org was registered.

Source: https://web.archive.org/web/20080624033758/http://www.anonymousspeech.com/anonymous_payment.aspx

At that time, AnonymousSpeech accepted cash mailed to Switzerland, bank transfers, and payments via E-Gold, a gold-backed electronic payment system.

Even the details for mailing cash were spelled out explicitly. The company accepted US dollar, Japanese yen, euro, and Swiss franc banknotes, and recommended sending them via registered mail. If the exact amount could not be paid in banknotes, it was rounded up—for example, if $41.23 was owed, the user would simply mail $45.

As for which payment method was actually used for bitcoin.org back then, it remains a mystery to this day.

Craig Wright, who for years claimed to be Satoshi Nakamoto, asserted that the domain registration fee was paid with his own credit card. He also produced a bank record showing a payment of 687 AUD to Anonymous Speech in an attempt to corroborate that he had purchased the Vistomail email account used by Satoshi. However, that record was ultimately ruled a forgery by the UK High Court.

Intriguingly, following both the domain and email leads eventually points to the same individual—Michael Weber.

In 2014, a Business Insider investigation found that some of AnonymousSpeech's payment details, as well as the domain registration records for Vistomail—the email provider Satoshi used when first publicly releasing the Bitcoin whitepaper—were both linked to this self-described Swiss software developer living in Japan. The two providers even used the same Tokyo address.

However, reporters' attempts to reach Weber via phone numbers in Japan and Mexico, as well as multiple email addresses, went unanswered. Malmi confirmed that Weber was the contact person for AnonymousSpeech's domain registration business, and beyond that had no other connection to Bitcoin.

And with that, this line of investigation came to an end.

## The Mystery of Satoshi Nakamoto's Birthday and Time Zone

Beyond minimizing the leakage of personal information, did Satoshi Nakamoto also intentionally leave behind misleading details?

The most widely discussed example is undoubtedly his birthday.

In fact, on his P2P Foundation profile page, Satoshi Nakamoto only publicly displayed information such as his age, gender, and location, without directly showing his date of birth.

*(Original caption: Snapshot on Archive from May 28, 2011)*

However, someone came up with a brute-force method—watching his age.

On April 2, 3, and 4, 2014, the age displayed on Satoshi Nakamoto's profile page remained 38. On April 5, that number changed to 39.

That same day, researcher Gwern posted on Reddit announcing that he had deduced the birth date registered for Satoshi Nakamoto's account—April 5, 1975.

At first, Gwern did not notice anything unusual about this date and even thought it was likely Satoshi Nakamoto's real birthday.

That was until another user connected it to two major events in U.S. monetary history.

On April 5, 1933, U.S. President Franklin D. Roosevelt signed Executive Order 6102, requiring individuals and institutions within the United States to surrender most of their gold coins, gold bullion, and gold certificates within a specified deadline.

On December 31, 1974, U.S. restrictions on the private purchase, possession, and sale of gold were officially lifted. Consequently, 1975 became the first full calendar year after those restrictions were removed.

Thus, a widely circulated theory holds that Satoshi Nakamoto combined the month and day on which the United States restricted gold ownership with the year in which the freedom to hold gold was restored, forming his fictional birthday.

For someone later credited with creating "digital gold," such a coincidence is certainly thought-provoking.

In addition to his birthday, the timestamp information left behind by Satoshi Nakamoto is equally puzzling.

In November 2020, a CoinDesk study found that in two emails Satoshi Nakamoto sent to Hal Finney (the recipient of the first Bitcoin transaction) in January 2009, the email headers showed a time zone of UTC+8, which did not match the UTC+9 time zone used in Japan.

Even stranger, according to the chronological order recorded in the email headers, Finney's mail server appeared to have received both emails before Satoshi Nakamoto's mail server had even received them.

Although misconfigured clocks or time zone settings can cause such anomalies, multiple emails Satoshi Nakamoto had previously sent to the Cryptography Mailing List did not exhibit the same timing discrepancy.

To determine where Satoshi Nakamoto actually lived, in 2020 The Chain Bulletin compiled 539 of his Bitcointalk forum posts, 169 code commits, and 34 public emails—a total of 742 activity timestamps—in an effort to reconstruct his daily schedule.

However, even with 742 timestamps in hand, researchers were still unable to narrow Satoshi Nakamoto's activity down to a single time zone. Greenwich Mean Time, U.S. Eastern Time, and U.S. Pacific Time could all reasonably explain his daily schedule. Combining clues such as the front-page headline from the UK's *The Times* referenced in the Genesis block, the researchers ultimately leaned toward London.

As for how many of these overlapping clues were deliberate smokescreens planted by Satoshi Nakamoto, there is still no definitive conclusion.

## Even the BitcoinTalk Forum Administrator Wasn't Worried About Satoshi Nakamoto Being Exposed

On April 17, 2013, BitcoinTalk administrator theymos stated on the forum that he might publish Satoshi Nakamoto's private messages and backend-logged IP addresses eight years later, as those materials held immense value for historical research.

He then added in parentheses: "However, as far as I can tell, he always used Tor."

Five years later, theymos changed his mind. On December 9, 2018, he explicitly stated in another post that upon reconsideration, he would not publish Satoshi Nakamoto's private messages in 2021.

Interestingly, what made him change his mind was actually concern that the people who had corresponded with Satoshi Nakamoto might have their identities exposed.

"I am sure that no one will figure out Satoshi Nakamoto's identity no matter what information is disclosed." What theymos was truly worried about were the people who corresponded with Satoshi Nakamoto. Even if obvious sensitive information were scrubbed before publishing the private messages, outsiders might still deduce the real identities of some correspondents through details such as writing style and knowledge background.

As for whether these private messages would ever be released in the future, he half-jokingly remarked that perhaps 50 years from now, when Bitcoin rules the world and historians are desperate to understand this chapter of history, it could be reconsidered.

theymos's confidence in Satoshi Nakamoto's ability to remain anonymous was not unfounded.

In a research article updated on December 22, 2026, the Bitcoin Institute noted that between February 11 and February 13, 2009, Satoshi Nakamoto sent five emails to the P2P Foundation research mailing list. Researchers compared the four originating IP addresses in the email headers against historical Tor node records and found that all of them corresponded to Tor exit nodes at the time.

Moreover, judging from Satoshi Nakamoto's private correspondence with other developers, his vigilance regarding privacy extended far beyond simply using anonymity tools.

## An Anonymous Creator's Vigilance Toward Anonymity

In 2024, due to his involvement in the litigation between COPA and Craig Wright, Malmi publicly released some of the private emails from Satoshi Nakamoto that he had preserved, giving the outside world a glimpse into the Bitcoin creator's privacy awareness.

In June 2010, Satoshi Nakamoto told Malmi that someone wanted to donate $2,000 to the Bitcoin project, and hoped Malmi could serve as the project's treasurer and receive the donation in cash by mail.

When asking for a mailing address, Satoshi Nakamoto also specifically instructed that the donor wished to remain anonymous, so Malmi should keep the origin of the envelope confidential.

Even without bank transfer records, and even though the envelope contained cash, Satoshi Nakamoto still accounted for the geographic information that the envelope itself might reveal.

Just over ten days later, however, this Bitcoin creator—who placed such great importance on anonymity—proactively removed the word "anonymous" from the official Bitcoin website.

On July 6, 2010, in an email titled "Anonymity and Homepage Changes," Satoshi Nakamoto told Malmi that the promotion of Bitcoin's anonymity should be downplayed so users would not mistakenly assume that simply using Bitcoin would automatically hide their identities. He worried that if the limitations of anonymity were not clearly explained to users beforehand, Bitcoin would face far stronger backlash later on once someone traced transaction histories and uncovered information users thought they had hidden.

To that end, Satoshi Nakamoto added instructions for using Tor at the bottom of the official website, and reminded users to avoid disclosing any information that could link a Bitcoin address to their real identity and to use a new Bitcoin address every time they received a payment.

As early as Section 10 ("Privacy") of the Bitcoin whitepaper, Satoshi Nakamoto had already discussed a similar issue: once the owner of a public key is revealed, other transactions linked to it could also be exposed.

That same risk applied equally to Satoshi Nakamoto himself.

An email address, an IP address, or a folder might seem inconsequential on its own. Yet once any single link becomes tied to a real-world identity, the public information accumulated in the past can become mutually corroborating evidence.

No one anticipated that just a few months later, Satoshi Nakamoto would make his final public statement on BitcoinTalk.

On December 12, 2010, Satoshi Nakamoto published his final BitcoinTalk forum post. Its contents were still routine technical updates, with no farewell and no hint of an impending departure.

On April 23, 2011, when developer Mike Hearn asked whether he planned to rejoin the community, Satoshi Nakamoto replied that he had moved on to other things and that Bitcoin was in good hands with Gavin (an early Bitcoin core developer) and everyone else.

Three days later, in an email to Gavin Andresen, he made a special request, asking Gavin that when speaking publicly about Bitcoin, he avoid portraying Satoshi Nakamoto as a shadowy, mysterious figure behind the scenes, and instead talk more about the open-source project itself and give credit to the other contributors.

Over the decade-plus that followed, the techniques available to investigators grew increasingly advanced, and research into the traces left behind by Satoshi Nakamoto became so meticulous that it even examined the temporary filename generated when he exported a PDF file.

Today, 18 years have passed since the release of the Bitcoin whitepaper. We know more and more about Satoshi Nakamoto—yet the single question of who he is still remains unanswered.

---

## Reference Summary

1. https://x.com/jconorgrogan/status/2136853014677733380 → [Local Archive](../../06-external-references/references/01-conor-grogan-whitepaper-pdf-id.md)
2. https://bitslog.com/2014/06/19/how-you-will-not-uncover-satoshi/ → [Local Archive](../../06-external-references/references/02-bitslog-how-you-will-not-uncover-satoshi.md)
3. https://bitcointalk.org/index.php?topic=5951.msg87599 → [Local Archive](../../06-external-references/references/03-bitcointalk-5951-whois-bitcoin-org.md)
4. https://web.archive.org/web/20080624033758/http://www.anonymousspeech.com/anonymous_payment.aspx → [Local Archive](../../06-external-references/references/04-anonymousspeech-payment-2008-archive.md)
5. https://web.archive.org/web/20250307185016/https://www.businessinsider.com/swiss-software-developer-bitcoin-2014-4 → [Local Archive](../../06-external-references/references/05-business-insider-swiss-developer-michael-weber-2014.md)
6. https://www.judiciary.uk/wp-content/uploads/2024/05/COPAv-Wright-Judgment-Appendix.pdf → [Note](references/11-unfetched-references.md)
7. https://www.coindesk.com/markets/2020/11/26/previously-unpublished-emails-of-satoshi-nakamoto-present-a-new-puzzle → [Note](references/11-unfetched-references.md)
8. https://chainbulletin.com/satoshi-nakamoto-lived-in-london-while-working-on-bitcoin-heres-how-we-know → [Local Archive](../../06-external-references/references/06-chainbulletin-satoshi-lived-in-london-2020.md)
9. https://bitcoin-institute.org/entries/analysis/2009-01-10-satoshi-ip-address-traces → [Local Archive](../../06-external-references/references/07-bitcoin-institute-satoshi-ip-address-traces-2026.md)
10. https://mmalmi.github.io/satoshi/ → [Local Archive (Key Quote Excerpts)](../../06-external-references/references/08-mmalmi-satoshi-sirius-emails-2009-2011-excerpts.md)
11. https://bitcointalk.org/index.php?topic=2228.msg29491 → [Local Archive](../../06-external-references/references/09-bitcointalk-2228-satoshi-last-post-0.3.19.md)
12. https://www.guvnir.com/collections/satoshi/documents/ba07769ef96d15dd8630b320d62bb7c1/ → [Local Archive](../../06-external-references/references/10-guvnir-satoshi-gavin-alert-key-2011-04-26.md)

## Recommended Series Reading

- "Crypto Story Club ① | A Misspelled Death Certificate Uncovers Canada's Largest Crypto Exchange Fraud" (https://foresightnews.pro/article/detail/100568)
- "Crypto Story Club ② | Inside North Korea's Hacking Empire: For Every $100 Stolen On-Chain, $85 Flows to Pyongyang" (https://foresightnews.pro/article/detail/101405)
- "Crypto Story Club ③ | The Mystery of Satoshi Nakamoto's Wallet: Are Those One Million Bitcoins Really His?" (https://foresightnews.pro/article/detail/102241) → [Local Archive](karenz-crypto-stories-03-satoshi-wallet-mystery.md)
