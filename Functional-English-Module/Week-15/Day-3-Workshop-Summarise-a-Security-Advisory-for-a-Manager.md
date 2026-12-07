# English Week 15, Day 3: Workshop: Summarise a Security Advisory for a Manager

**Type:** Workshop (practical)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, two highlighters, a timer, your phone (to record yourself), Days 1 and 2 open

---

## Yesterday, today, tomorrow

- **Yesterday:** **paraphrasing, quoting and citing**: their idea, your words, their name. Patchwriting, quoting exactly, Harvard references, plagiarism (on purpose or not), and the honest use of AI. Bilal's similarity score went from 27% to 6%, and his declaration said exactly what the grammar checker did.
- **Today:** the workshop. A real-style **vendor security advisory** arrives at 08:30. Your manager has a meeting at 09:15 and needs to know: **what is it, does it affect us, and what are we doing?** You'll study a model, fix a bad summary, plan, write a short summary email, and then say it out loud in 30 seconds.
- **Tomorrow:** 20 practice exercises.

## Our story: Limited exploitation (English, Chapter 73)

On Thursday, at 08:31, Kev shouted across the SOC.

"**Talvik!** Advisory just dropped. Gateway. Auth bypass. Critical. **Everyone's getting owned!**"

Northstar's staff connected to the network from home through two **Talvik Gateway** appliances. Bilal opened the advisory. It was 600 words long, with a table of versions, a list of log entries to look for, and a lot of careful language.

At 08:36, Priya appeared at the SOC door with her coat still on. "I've just seen Kev's message in the channel. I'm with the CEO at 09:15. I need to know three things: what it is, whether it affects us, and what we're doing. Bilal, write it. Kev, find out what version we're running. Marta, check the logs."

Bilal started to write. His first sentence was: *Talvik Gateway is being actively exploited by attackers worldwide and all versions are affected.*

He stopped. He'd learned something on Thursday last week. He opened the advisory again and looked for the exact words.

*Talvik is aware of **limited exploitation** of this vulnerability.*

Limited. Not *worldwide*. And not *all versions*: only **7.2.0 to 7.2.4**. Kev's shout and his own fear had written that sentence, not the advisory.

At 08:44, Kev came back. "We're on **7.2.3**. Both gateways. **But** the management interface isn't on the internet. Ravi locked it to the admin network two years ago."

At 08:51, Marta: "No signs of it in the logs. I checked the last 30 days for the entries in the advisory."

Bilal wrote the summary in nine minutes, with the advisory closed. Then he opened it again and checked every number. He sent it at 09:03:

> *Subject: Talvik Gateway vulnerability: we're affected, low risk, patching tonight*
>
> *Priya,*
>
> *Talvik published a critical vulnerability in its Gateway this morning: an attacker who can reach the management interface can log in as an admin without a password. Talvik says it is aware of "limited exploitation".*
>
> *We run an affected version (7.2.3) on both gateways, but our management interface can only be reached from the admin network, which makes this much harder to exploit. Marta found no signs of exploitation in the last 30 days of logs.*
>
> *Ravi's team will install the fix (7.2.5) tonight at 22:00, with about 15 minutes' downtime for remote staff. I'll confirm when it's done.*
>
> *Advisory: TSA-2026-07 (link)*
> *Bilal*

Priya read it on her phone in the lift. At 09:05, she replied: *Clear. Thank you.* At 09:14, she forwarded it to the CEO with one word added at the top: *FYI.*

Kev read it over Bilal's shoulder. "*Limited exploitation*," he said. "You know what that means, though. It means someone's getting owned."

"Probably," said Bilal. "But Talvik didn't say that. If I write it, the CEO thinks Talvik said it."

Kev opened his mouth, closed it, and went to get a coffee.

> **Big question for you:** Kev's sentence (*everyone's getting owned*) and Bilal's first sentence (*actively exploited worldwide, all versions*) were both more exciting than the advisory. Why do people make security news sound worse than it is? What happens to a security team's reputation if they do it every week?

---

## How to work today

1. **Reader and question first:** Priya; *What is it? Does it affect us? What are we doing?*
2. **Close the source** before you write (Day 1); **check it** after.
3. **Keep the certainty:** *may, limited, some, in certain configurations* stay in your summary (Day 1, Part 5).
4. **Attribute:** *Talvik says...* for the vendor's claims; your own facts (*we run 7.2.3*) need no attribution. Short quotes only when the exact words matter (Day 2).
5. **BLUF** (Week 12) and a **subject line that tells the whole story** (Week 13).

---

## Task 1: Study the advisory and a model summary (20 minutes)

### The advisory

Read it **once quickly** (skim), then **once carefully**. Use two highlighters: one for **main ideas** and one for **numbers and facts that Priya needs**. Don't highlight more than a quarter of it.

> **Talvik Security Advisory TSA-2026-07**
> **Talvik Gateway: Authentication bypass in management interface**
> **Published:** 4 June 2026, 07:00 UTC **Severity:** Critical (CVSS 9.8)
>
> **Summary.** A vulnerability in the management web interface of Talvik Gateway may allow an unauthenticated remote attacker to bypass authentication and obtain administrative access to the appliance. Talvik is aware of limited exploitation of this vulnerability.
>
> **Affected products.** Talvik Gateway versions 7.2.0 to 7.2.4. Versions 7.1.x and earlier are not affected. Talvik Gateway Cloud is not affected; the cloud service was updated on 2 June 2026 and customers do not need to take any action.
>
> **Description.** Under certain conditions, the management interface does not correctly validate session tokens in requests to the `/mgmt/api/` endpoint. An attacker who can send requests to the management interface may exploit this to perform any administrative action, including creating new administrator accounts, changing the configuration and reading stored credentials. Successful exploitation requires network access to the management interface. Appliances where the management interface is not exposed to untrusted networks are at significantly reduced risk.
>
> **Exploitation.** Talvik is aware of a limited number of customers whose appliances have been compromised. In the cases investigated so far, the management interface was exposed to the internet. Talvik recommends that all customers check for the indicators of compromise listed below.
>
> **Solution.** Upgrade to Talvik Gateway 7.2.5 or later. The upgrade requires a restart of the appliance, which typically takes 10 to 15 minutes, during which remote-access connections will be unavailable.
>
> **Workaround.** If you cannot upgrade immediately, restrict access to the management interface to trusted internal networks only. This workaround reduces the risk but does not remove the vulnerability.
>
> **Indicators of compromise.** Administrator accounts that were not created by your team; log entries containing `mgmt-api: session accepted without token`; requests to `/mgmt/api/` from unexpected IP addresses, including 192.0.2.77 and 198.51.100.140.
>
> **Acknowledgements.** Talvik thanks an external researcher for reporting this issue.

### A model summary (of a **different** advisory)

> *Subject: Quillon Mail Filter update: not affected, no action needed*
>
> *Priya,*
>
> *Quillon published a high-severity vulnerability in its on-premises Mail Filter yesterday. It may let an attacker crash the filter with a specially crafted email, which would stop incoming email until it restarts. Quillon says it has not seen any exploitation.*
>
> *We aren't affected: we use Quillon's cloud service, which Quillon fixed last week. No action is needed from us.*
>
> *Advisory: QSA-2026-112 (link)*
> *Jess*

### Questions

1. Find the **three** things Priya needs (what, affects us?, action) in Jess's model. How many sentences does each take?
2. Jess's subject line has two parts. What are they? Why is the subject line almost a summary on its own?
3. Find **two** words in the Quillon model that keep the advisory's certainty.
4. In the Talvik advisory, find **three** phrases that limit the danger (they make it smaller or less certain). Why must they stay in a summary?
5. Which parts of the Talvik advisory are **for engineers**, not for Priya? Name **three**.
6. The advisory says *CVSS 9.8*. Does Priya need this number? What would you write instead?

---

## Task 2: Fix a bad summary (15 minutes)

At 08:40, someone else in the SOC wrote this and sent it to the managers' channel before Bilal's arrived.

> *URGENT!!! Talvik Gateway has a CRITICAL auth bypass vuln (CVSS 9.8!!) in /mgmt/api/ where session tokens are not correctly validated under certain conditions allowing unauthenticated remote attackers to obtain administrative access and perform any administrative action including creating admin accounts and reading creds. It's being exploited in the wild. All Talvik customers are affected. We need to patch everything ASAP. IOCs: 192.0.2.77, 198.51.100.140.*

1. Find **at least eight** problems. Use these headings: *certainty changed / collage (copied) / for the wrong reader / missing information / tone and format.*
2. Which **two** sentences say something the advisory **doesn't** say? Find the advisory's exact words for each.
3. What does the reader still not know after reading it? Write **three** questions Priya would ask.
4. Rewrite **only the first sentence** so that Priya would understand it in the lift.

---

## Task 3: Plan (15 minutes)

1. **Reader and question.** Write them at the top of a page.
2. **Keywords, not sentences.** With the advisory **closed**, write the main ideas from memory, in keywords. Example: *mgmt interface → admin, no password / limited exploitation / 7.2.0–7.2.4.* Then open it and check.
3. **Sort** everything into three columns:

| For Priya | For the engineers (link only) | Not needed |
|---|---|---|
| | | |

Put these in the right column: *the `/mgmt/api/` endpoint; 7.2.3 on both gateways; limited exploitation; CVSS 9.8; the IOC log text; 15 minutes' downtime; Talvik Gateway Cloud not affected; the external researcher; management interface only on the admin network; fix tonight 22:00; no signs in our logs; reading stored credentials.*

4. **Our facts.** Kev and Marta's answers are **your** facts, not Talvik's. Which of them make Priya less worried? Which one still needs action?
5. **Subject line.** Write three possible subject lines (under 10 words, three parts: *what / affects us? / action*). Choose the best.

---

## Task 4: Write it (20 minutes)

Write the email to Priya. Rules:

- **Under 130 words** (not counting the subject line and the link). Check with a word counter.
- **Subject line** = the whole story (*what: affected? action*).
- **First paragraph:** what it is, in plain English, with **Talvik's** words for exploitation (*limited*).
- **Second paragraph:** does it affect **us**, and how much? Include the fact that **reduces** our risk.
- **Third paragraph:** what we're doing, who, when, and the effect on staff (downtime). One promise: *I'll confirm when it's done.*
- **The advisory's ID and a link** at the end, for anyone who wants detail.
- **No** CVSS number, no endpoint, no IOC list, no capitals for emphasis, no exclamation marks.

**Check before sending:**
- [ ] Every number matches the advisory or our own facts.
- [ ] *Limited* is still *limited*. *May* is still *may*. Nothing is *worldwide* or *all*.
- [ ] Talvik's claims are attributed (*Talvik says*); our facts aren't.
- [ ] No sentence of more than about 25 words.
- [ ] No more than four words in a row copied from the advisory, except a short quote in quotation marks.
- [ ] Priya could make a decision from the subject line and first paragraph alone.

**Then:** compare your email with Bilal's in the story. Write **one** thing yours does better and **one** thing his does better.

---

## Task 5: Say it in the lift (10 minutes)

Priya calls you from the corridor at 09:12: *"I'm about to go in. Thirty seconds. Tell me."*

1. **Prepare** a 30-second spoken version. Start with the answer: *We're affected, but the risk is low, and we're patching tonight.* Then the *because*.
2. **Record** it. Under 30 seconds?
3. **Practise two answers** (one or two sentences each):
   - Priya: *"Kev says everyone's getting owned. Is he right?"*
   - Priya: *"The CEO will ask: why not patch now, this morning?"*
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 15, Talvik advisory to Priya, 30 seconds, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Analysis** (Tasks 1 and 2) | many wrong | most answered; some problems found | Task 1 well answered; 8+ problems and the two false sentences found in Task 2 |
| **Selection** (Task 3) | engineer details in Priya's column | mostly right; one or two wrong | correct columns; our facts separated from Talvik's; a 3-part subject line |
| **Accuracy and certainty** (Task 4) | a number wrong, or *limited* became *widespread* | accurate but one limit lost | every number checked; all limits kept; claims attributed |
| **Plain English and structure** (Task 4) | collage; jargon; no BLUF | clear but long, or one part missing | under 130 words; what / us / action; own words; no jargon |
| **Speaking** (Task 5) | did not record | recorded once, or over 30 seconds | recorded twice, under 30 seconds, both answers practised |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Highlighted the advisory and answered the Task 1 questions.
- [ ] Found 8+ problems in the bad summary, and rewrote its first sentence (Task 2).
- [ ] Planned in keywords with the advisory closed, and sorted the columns (Task 3).
- [ ] Wrote and checked the email (Task 4).
- [ ] Recorded the 30-second lift version twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**Underline the limits.** When you read any advisory, report or news story about security, underline the words that make it **smaller** or **less certain**: *may, some, limited, under certain conditions, in our sample, versions X to Y, not affected*. These are the words that frightened writers drop, and they're often the most important words for your organisation. A summary that keeps them is trusted. A summary that drops them is exciting once, and then ignored.

## Study tip

**Subscribe and summarise.** Choose one real vendor or national security centre that publishes advisories (your university's systems, your phone's maker, a product you use). When a new advisory comes out, write a three-line summary for an imaginary manager: *what / does it affect us? / action*. Do one a week. After two months, you'll read advisories faster than most people in the industry, and your summaries will be ready when someone like Priya stands at the door with her coat on.

---

## Connections: how today links to everything else

- **Week 6:** modal verbs of risk: *may, could, is likely to*.
- **Week 9:** skimming and scanning the advisory.
- **Week 11:** conditionals: *if an attacker can reach the interface...*
- **Week 12:** BLUF and plain English.
- **Week 13:** subject lines, and incident updates with *I'll confirm when...*
- **Days 1 and 2:** summarising, certainty, attribution, and short quotes.
- **Week 17:** the executive summary of a security report.
- **Week 20:** explaining tech to non-technical people, and handling questions.
- **Week 24:** the capstone board briefing.

## End of English, Chapter 73

At 22:00, Bilal stayed late to watch the upgrade with Ravi's team. Owen ran it. The first gateway restarted in eleven minutes, the second in thirteen. At 22:31, Bilal sent one line to Priya: *Both Talvik gateways upgraded to 7.2.5 at 22:24. Remote access working normally.*

The next morning, Priya stopped at the SOC door again. "The CEO asked me something yesterday," she said. "After he read your email. He asked why the security team's messages had started to make sense." She looked at Kev. "I said we'd started checking what the vendor actually wrote."

Kev raised his coffee cup. "I'll have you know," he said, "my message was accurate. In spirit."

"Your message," said Marta, without looking up from her screen, "was a collage. Of your feelings."

The SOC laughed, Kev loudest of all. Later, Bilal saw him reading the Talvik advisory again, slowly, with a pen, underlining the word *limited*.

---

## A word for you before you sleep

Today you did the job that most people in security do badly: you turned a frightening, technical document into a calm, accurate message that a busy person could act on in a lift. That isn't only English. It's judgement: knowing what matters to **this** reader, keeping the limits, and saying what **we** are doing. Managers trust the people whose messages are the right size, every time. Tomorrow: 20 exercises, and Ayesha's Sunday lesson about copying.

---

## Notes (hard words explained)

- **Security advisory:** an official notice from a vendor or a government body about a vulnerability: what's affected, how serious it is, and how to fix it.
- **Appliance:** a dedicated hardware or virtual device that does one job, such as a firewall or VPN gateway.
- **Management interface:** the web page or API used by administrators to configure a device. It should never be open to the internet.
- **Authentication bypass:** a flaw that lets someone get access without logging in properly.
- **CVSS:** Common Vulnerability Scoring System: a score from 0 to 10 for how severe a vulnerability is, in general (not for your organisation in particular).
- **Limited exploitation:** a vendor's phrase meaning that a small number of real attacks are known. It doesn't say how many, or who.
- **Workaround:** a temporary way to reduce a problem until a proper fix is installed.
- **Indicators of compromise (IOCs):** signs that a system may have been attacked: IP addresses, log entries, file names, unexpected accounts.
- **In the wild:** used by real attackers, not just in a lab.
- **In spirit:** in its general feeling or intention, not in its exact facts. (Kev's joke.)
