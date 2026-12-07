# English Week 15: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Many answers this week are your own writing: the examples here show **one** good way. Check yours against the five steps (*read, note, close, write, check*) and the rule *their idea → their name*.

> **About the references:** the answers use the common Cite Them Right Harvard pattern from Day 2. LJMU's own version may differ in small details (punctuation, italics). For your degree, LJMU's guide wins.

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** Any four: it's **shorter**; it has only the **main ideas**; it's in **your own words**; it's **accurate** (nothing changed, nothing added); it's written for a **reader and purpose**. *(It isn't the original with words removed, a collage, or your opinion.)*

**2.** (a) **main idea** (b) **example** (c) **background** (d) **supporting detail**.
*Reason:* (d) is a number that supports (a). (b) is one story about one hospital.

**3.** **read → note → close → write → check.** The most important is **close**: if you write with the source open, you'll copy its words and structure, and you won't know whether you understood it.

**4.** Example: *Chapter 71 shows that a summary made of a report's own sentences is hard to understand, while a summary written with the report closed, in your own words, is clear and useful.*

**5.** (a) **recommends** (or *advises*) (b) **suggests** (or *shows*: but *may* fits *suggests* best) (c) **argues** (or *claims*: *claims* shows you doubt it).

**6.** (a) The summary **lost the certainty**: *may* became a fact. → *AI may make phishing more convincing.* (b) The summary **lost the limit**: 200 UK retailers became *most companies*. → *In a survey of 200 UK retailers, ...*

**7.** **TL;DR** = *too long; didn't read*: a one-line summary at the top. Example: *TL;DR: Corvel says AI phishing and data-theft ransomware are rising; both apply to us (suppliers, StaffHub MFA).*

---

## Day 2: Revision questions

**1.** (a) **quote** (an exact legal definition) (b) **summarise** (c) **paraphrase**.

**2.** **Patchwriting** is copying a source's sentence and swapping some words for synonyms, but keeping its structure. It's plagiarism because the **structure** (and many of the words) are still the source's, and usually there's no citation, so the reader thinks it's your writing and your idea.

**3.** **No.** It's patchwriting: same structure, same order, with *successful → effective, rely on → depend on, stop → prevent, carefully → with care*. And there's no citation. A real paraphrase: *Phishing emails usually try to make the victim hurry, because a person in a hurry doesn't stop to check (Author, Year).*

**4.** *Anderson, R. (2020) \*Security engineering: a guide to building dependable distributed systems\*. 3rd edn. Indianapolis: Wiley.*

**5.** (a) *(Ferrowave, 2025)*: comma before the year; no full stop inside. (b) *(Anderson, 2020, p. 45)*: surname only; *p.* not *page*. (c) *(Doyle et al., 2026)*: *et al.* for three or more authors (check LJMU's rule).

**6.** (a) **...** = words left out. (b) **[ ]** = words you added to make it clear. (c) **[sic]** = the mistake is in the original, not yours.

**7.** Any three, with a way to avoid each:
- It can **invent sources** → never cite anything you haven't found and read yourself.
- It can give **old or wrong facts** → check facts in the original source.
- It can **change your meaning or certainty** when "improving" your writing → compare its version with yours, sentence by sentence.
- It can **write for you**, so you don't learn and break the rules → check the module's rules, declare what you used, and keep the thinking yours.

---

## Day 3: Workshop

### Task 1: The advisory and the model

**1.** *What:* the first paragraph (two sentences: the vulnerability, and Quillon says no exploitation). *Affects us?:* one sentence (*We aren't affected: we use Quillon's cloud service...*). *Action:* one short sentence (*No action is needed*).

**2.** **What** (*Quillon Mail Filter update*) and **affects us + action** (*not affected, no action needed*). Priya can stop reading after the subject line if she wants: it is a summary on its own.

**3.** *may* (*It may let an attacker...*) and *says* / *has not seen any exploitation* (Quillon's claim, attributed).

**4.** Any three: *may allow*; *limited exploitation*; *Under certain conditions*; *requires network access to the management interface*; *not exposed to untrusted networks are at significantly reduced risk*; *versions 7.2.0 to 7.2.4* (not all versions); *7.1.x and earlier are not affected*; *Cloud is not affected*. They must stay because they decide **whether and how much it affects us**. Drop them, and the summary becomes frightening and false.

**5.** Any three: the `/mgmt/api/` endpoint and session-token details; the IOC log text and IP addresses; the CVSS score; the external researcher; Talvik Gateway Cloud (unless we use it).

**6.** No. CVSS is a general score, not our risk. Instead: *a critical vulnerability* in the first sentence, and then **our** risk: *low for us, because...*.

### Task 2: The bad summary

**1.** Problems (any eight):
- **Certainty changed:** *being exploited in the wild* (the advisory says *limited exploitation*); *All Talvik customers are affected* (only 7.2.0–7.2.4; not Cloud; not 7.1.x).
- **Collage:** *session tokens are not correctly validated under certain conditions allowing unauthenticated remote attackers to obtain administrative access* is copied almost word for word.
- **Wrong reader:** CVSS 9.8; `/mgmt/api/`; *vuln*, *creds*, *IOCs*; the IP addresses.
- **Missing information:** whether **we** are affected; our version; our management interface; whether we've found any signs; who is doing what, and when; the downtime; the advisory ID or link.
- **Tone and format:** *URGENT!!!*; capitals; *ASAP*; one 50-word sentence; *patch everything* (vague).

**2.** *It's being exploited in the wild.* → advisory: *Talvik is aware of limited exploitation of this vulnerability.* *All Talvik customers are affected.* → advisory: *Talvik Gateway versions 7.2.0 to 7.2.4. Versions 7.1.x and earlier are not affected. Talvik Gateway Cloud is not affected.*

**3.** Examples: *Are we affected? Is anyone attacking us? What are we doing, and when? Will staff lose remote access?*

**4.** Example: *Talvik has published a critical flaw in its Gateway that may let an attacker who can reach the admin page log in as an administrator without a password.*

### Task 3: Plan

| For Priya | For the engineers (link only) | Not needed |
|---|---|---|
| limited exploitation; 7.2.3 on both gateways; management interface only on the admin network; no signs in our logs; fix tonight 22:00; 15 minutes' downtime | the `/mgmt/api/` endpoint; the IOC log text; reading stored credentials *(could be in either; one plain phrase like "full admin control" covers it for Priya)*; CVSS 9.8 | Talvik Gateway Cloud not affected (we don't use it); the external researcher |

**4.** *Management interface only on the admin network* and *no signs in our logs* make Priya less worried. *7.2.3 on both gateways* still needs action: we're running an affected version.

**5.** Examples: *Talvik Gateway flaw: we're affected, low risk, patching tonight* ✅ / *Talvik vulnerability: low risk for us, fix at 22:00* / *Talvik Gateway: affected, fix tonight*.

### Task 4: Example email

Bilal's email in the story (99 words, not counting the subject line and link) is a full-mark model. Here's another way (98 words):

> *Subject: Talvik Gateway flaw: affected, low risk for us, fix tonight*
>
> *Priya,*
>
> *Talvik has published a critical flaw in its Gateway, the system staff use to connect from home. It may let someone who can reach the admin page take full control without a password. Talvik says it knows of "limited exploitation".*
>
> *Both our gateways run an affected version, but our admin page isn't on the internet, so the risk to us is low. Marta has checked 30 days of logs and found no signs of an attack.*
>
> *Ravi's team will install the fix tonight at 22:00. Remote access will stop for about 15 minutes. I'll confirm when it's done.*
>
> *Advisory: TSA-2026-07 (link)*

### Task 5: Model answers to Priya

- *"Kev says everyone's getting owned."* → *"Talvik says there's limited exploitation, and the cases they know about had the admin page on the internet. Ours isn't, and we've found no signs in our logs."*
- *"Why not patch now?"* → *"The upgrade stops remote access for about 15 minutes, and the risk to us is low. Tonight affects nobody. If anything changes today, we'll patch immediately."*

---

## Day 4: Practice exercises

### Section A: Summarising

**A1.** (a) **main idea** (b) **background** (c) **example** (d) **supporting detail** (e) **main idea** (the solution is a main point of the article).

**A2.** (a) **finds** (b) **claims** (c) **recommends** (d) **warns** (e) **concludes**.
*Reason:* (b) no evidence → *claims*. (d) a possible future danger → *warns*.

**A3.**
(a) *The flaw may let attackers read some configuration files.*
(b) *In a survey of 150 UK schools, 41% had no backup policy.*
(c) *The vendor says it is aware of limited exploitation.*
(d) *Versions 3.0 to 3.4 are affected.*

**A4.** Example (30 words): *Helmsby's 2026 review finds that attackers increasingly phone help desks pretending to be employees to get passwords reset, and recommends calling staff back on a number the company already holds.*
*Check:* source + reporting verb ✅; the attack ✅; the defence ✅; under 35 words ✅; social-media details and the 58/300 left out (that's fine).

**A5.** Example:
> *TL;DR: Attackers phone help desks pretending to be staff; a call-back rule stops it. We don't have one.*
>
> *Helmsby's 2026 review finds that attackers often call IT help desks pretending to be employees, using details from social media, to get passwords reset or MFA removed. It recommends a call-back rule: the help desk ends the call and rings the employee back on a number the company already holds. Our service desk resets passwords after checking only a name and staff number, which are easy to find or guess, and we have no call-back rule, so we are exposed to exactly this attack.*

*Reason:* the third sentence is **our** facts, so no *Helmsby says*.

### Section B: Paraphrasing and quoting

**B6.** (a) **PW**: same structure, swapped words (*not patched, simplest, get, first*). (b) **P**: new structure, starts from the attacker. (c) **PW**: same structure (*continue to be among the easiest methods... obtain an initial foothold*). (d) **P**: a condition (*If...*), new structure.

**B7.** Examples:
(a) *Instead of locking victims' files, more ransomware groups now copy the data and threaten to make it public (Corvel, 2026).*
(b) *Outside office hours, many small businesses have nobody watching their networks, because they don't employ enough security staff (Corvel, 2026).*
(c) *Even strict password rules help very little when staff use the same password for personal and work accounts (Corvel, 2026).*

**B8.**
(a) Missing **page number**: *Hartley (2021, p. 7) argues that security failures are often "caused by tired people, not stupid people".*
(b) Exact words with **no quotation marks**: *Ferrowave (2025) notes that "a single compromised supplier can provide access to hundreds of downstream customers at once".* (Or paraphrase it properly.)
(c) The quote is **dropped in alone**, with no introduction and **no citation**: *In its statement, Brightfield Facilities (2026) said only that "mistakes were made". This shows the company did not accept responsibility.*
(d) The words are **not exact**, and the change removes the certainty: *As Corvel (2026) says, "AI may make phishing more convincing".*

**B9.**
(a) *'Attackers who can reach the management interface ... may obtain administrative access.'*
(b) *'They [the attackers] stayed in the network for 41 days before anyone noticed.'* (or *'[The attackers] stayed in the network...'*)
(c) *'Your account will be suspend [sic] within 24 hours.'*

**B10.** Examples:
(a) *As Okafor (2024, p. 12) puts it, 'a protocol is a promise between strangers'. This is especially true of TCP's three-way handshake, in which two computers that have never communicated before agree, step by step, to trust each other's sequence numbers.*
(b) *In its statement, Brightfield Facilities (2026) admitted only that 'mistakes were made'. The passive voice allowed the company to accept that something went wrong without saying who was responsible.*

### Section C: Harvard references

**C11.**
(a) *(Corvel, 2026)*
(b) *(Anderson, 2020, p. 45)*
(c) *(Khan et al., 2026)*
(d) *Ferrowave (2025) found that...*
(e) *(National Cyber Security Centre, 2026)*

**C12.** *Shostack, A. (2014) \*Threat modeling: designing for security\*. Indianapolis: Wiley.*

**C13.** *Quillon (2025) \*Securing email for small businesses\*. Available at: https://quillon.example/guides/email (Accessed: 2 June 2026).*

**C14.** The five mistakes:
1. The list is **numbered**: Harvard reference lists aren't.
2. It's **not in alphabetical order**: Anderson, Corvel, Ferrowave, Okafor.
3. **Ferrowave** has no **Accessed** date.
4. **Corvel** has no **year**.
5. **Okafor, Emeka**: first names become **initials**: *Okafor, E.*

Corrected:
> *Anderson, R. (2020) \*Security engineering: a guide to building dependable distributed systems\*. 3rd edn. Indianapolis: Wiley.*
>
> *Corvel (2026) \*Threat landscape report 2026\*. Available at: https://corvel.example/reports/2026 (Accessed: 28 May 2026).*
>
> *Ferrowave (2025) \*Supply-chain security: a guide for growing businesses\*. Available at: https://ferrowave.example/guides/supply-chain (Accessed: 30 May 2026).*
>
> *Okafor, E. (2024) 'Teaching protocols as promises', \*Journal of Fictional Computing Education\*, 12(3), pp. 10–24.*

*(If you read Okafor's article online, add its DOI or URL: Available at: ... (Accessed: ...). If you read it in print, this is complete.)*

**C15.**
> *Hartley, S. (2021) \*People, not passwords: the human side of security\*. Manchester: Northgate Press.*
>
> *Helmsby (2026) \*Help-desk security review 2026\*. Available at: https://helmsby.example/reports/helpdesk-2026 (Accessed: 5 June 2026).*
>
> *Talvik (2026) \*Talvik Gateway: authentication bypass in management interface\*. Available at: https://talvik.example/advisories/tsa-2026-07 (Accessed: 4 June 2026).*

*Reason:* **Ha**rtley before **He**lmsby (second letter: a before e). The page number goes only in the in-text citation.

### Section D: Plagiarism, AI, and full tasks

**D16.**
(a) **No**: quoted, cited, page number. Correct.
(b) **Yes**: their idea needs their name, even in your words (accidental, but still plagiarism).
(c) **Yes**: **collusion**.
(d) **No**: common knowledge in the field. (If you're not sure, cite.)
(e) **Yes**: **self-plagiarism**, unless you asked and were allowed.
(f) **Yes**: their exact words need quotation marks, even when cited.

**D17.** Examples:
(a) *I used [tool name] to check the spelling and grammar of my final draft. I did not use it to write any sentences, produce ideas or find sources. All the content is my own.*
(b) *I used [tool name] to suggest search terms for finding sources on supply-chain attacks. I found, read and checked all the sources myself. The tool did not write any part of this essay.*

**D18.** Example:
> *Before you use either source, find it yourself: search the library catalogue and the web for the exact title, author and publisher. AI tools sometimes invent sources that look real, with real-sounding authors, publishers and URLs. If you find it, open it and read the part you want to use, then write the reference from the real source, not from the chatbot. If you can't find a source, don't use it, and don't cite anything you haven't read.*

*Reason:* source 1 may not exist (and the author's name is suspicious: it looks like a name from our story). Source 2 may be real, but a real-looking URL proves nothing until you open it.

**D19.** Example (recommendation: disable now; 93 words):
> *Subject: Northwind HelpDesk flaw: affected, guest portal off today, fix Tuesday*
>
> *Priya,*
>
> *Northwind has published a high-severity flaw in its on-premises HelpDesk. It may let anyone, without logging in, see tickets and attachments raised through the guest portal. Northwind says it isn't aware of any exploitation.*
>
> *We run an affected version (5.3.0), and the guest portal is on. About 40 to 50 suppliers use it each month, and some tickets contain invoices.*
>
> *I recommend that Jess turns off the guest portal today, because invoice details are valuable for fraud. Suppliers will email us until Owen's team installs the fix on Tuesday night. I'll confirm both.*
>
> *Advisory: NHD-2026-03 (link)*

*Also acceptable:* waiting until Tuesday, **if** you give a reason (*no known exploitation; disabling the portal would create work for 40 to 50 suppliers*) and keep the risk honest. The mark is for a clear recommendation with one reason.

**D20.** Example (130 words):
> *Help desks are an attractive target for attackers because their job is to solve problems quickly for people they cannot see. A recent review of 300 organisations found that almost one in five had received at least one call from someone pretending to be an employee in a single year, and that callers often used names and job titles taken from social media to make their story believable (Helmsby, 2026). As Hartley (2021, p. 98) argues, 'the help desk is often the weakest point, because it is designed to be helpful'. In other words, the quality that makes a help desk good for real staff is the same quality that attackers exploit. For this reason, controls such as a call-back rule protect the help desk without making it less helpful.*
>
> ***Reference list***
>
> *Hartley, S. (2021) \*People, not passwords: the human side of security\*. Manchester: Northgate Press.*
>
> *Helmsby (2026) \*Help-desk security review 2026\*. Available at: https://helmsby.example/reports/helpdesk-2026 (Accessed: 5 June 2026).*

*Check:* topic sentence of your own ✅; paraphrase with citation ✅ (*58 of 300* became *almost one in five*: still accurate); quote introduced, with a page number, and commented on ✅; closing sentence ✅; alphabetical list ✅.

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1.** (b): close the source.
**2.** (c): a long case study is an example.
**3.** (b): keeps *may* and *some*.
**4.** (c): *claims*.
**5.** (c): patchwriting.
**6.** (b): *(Corvel, 2026)*.
**7.** (b): when you read it.
**8.** (b): find it and read it yourself. *(Asking the AI if it's real doesn't help: it can be wrong about that too.)*

### Part B (2 marks each)

**9.** Example (25 words): *Corvel's 2026 survey finds that most ransomware incidents in UK companies started with stolen logins, often reused passwords, and recommends MFA everywhere and password managers.*
1 mark: source + reporting verb + main idea; 1 mark: accurate (*in UK companies* or *in its survey*), under 30 words, own words.

**10.** Example: *Because callers often know an employee's name, role and manager, their request to the help desk can sound completely genuine (Helmsby, 2026).*
1 mark: new structure, accurate; 1 mark: correct citation.

**11.** (a) *(Okafor, 2024)*: surname only; comma before the year. (b) *(Doyle et al., 2026, p. 12)*: *et al.*; *p.* not *page*; comma before the year. (1 mark each, for both corrections.)

**12.** *Ferrowave (2026) \*Ransomware recovery for small firms\*. Available at: https://ferrowave.example/guides/recovery (Accessed: 8 June 2026).*
2 marks: all parts in the right order; 1 mark: one part missing or wrong.

**13.** (a) **Yes**: exact words need quotation marks, even with a citation. (b) **No**: common knowledge in the field. (1 mark each, with a reason.)

### Part C (6 marks)

**14.** Example (86 words):
> *Subject: Corvel Endpoint Agent flaw: affected, fixing automatically, 12 lab laptops tomorrow*
>
> *Priya,*
>
> *Corvel has published a high-severity flaw in its Endpoint Agent for Windows. It may let someone who is already logged in to a laptop make themselves an administrator. Corvel says it isn't aware of any exploitation.*
>
> *All 520 of our laptops run an affected version, but the fix will install automatically within 72 hours. The only exceptions are 12 laptops in the test lab, which Owen's team will update by hand tomorrow morning.*
>
> *I'll confirm when all 520 are updated, by Thursday at the latest.*
>
> *Advisory: CEA-2026-11 (link)*

Use the six marking points. Check especially: Corvel's *may* and *not aware* are kept and attributed; the email says the risk needs someone **already on the laptop**; the 12 lab laptops have an owner and a time; no CVSS and no *privilege escalation* without explanation.
