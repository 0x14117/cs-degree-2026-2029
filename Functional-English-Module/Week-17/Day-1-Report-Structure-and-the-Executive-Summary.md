# English Week 17, Day 1: The Security Report: Two Readers and the Executive Summary

**Type:** Lecture
**Time:** about 1 hour 20 minutes
**You need:** your English notebook, your vocabulary notebook, two highlighters, and one real security report (a public penetration test summary, an annual threat report from a national security centre, or an anonymised report from your work or university)

---

## Welcome to Part 3

**Part 3: Professional English (B2 → C1).** For eight weeks, you'll work on the English that makes people **trust you with important things**: reports that go to a board, essays that are marked by strangers, meetings where you have to disagree politely, presentations, interviews, and the difficult conversations after an incident.

From today, the language in these lessons will be **a little more advanced**: longer sentences, more precise vocabulary, and more of the words that senior people use. Every hard word is still explained in the notes at the end. If a paragraph is difficult, read it twice: that's how C1 feels at the beginning.

## Yesterday, today, tomorrow

- **Last week:** the Part 2 midterm. Bilal got 46/50, Priya did the speaking section herself, and she put a draft of the **Q2 Quarterly Security Report** on his desk with one note: ***Bilal. 300 words. For the board. Two readers.***
- **Today:** **the structure of a security report**, its **two readers** (the executive and the engineer), and the most important page in it: the **executive summary**. How to turn a technical fact into a business consequence, and how to write about risk so that a board can make a decision.
- **Tomorrow:** **writing a finding**: title, severity, description, impact, evidence and recommendation, with precise verbs and no exaggeration.

## Our story: Two readers (English, Chapter 81)

On Monday, Bilal wrote the phishing section of the Q2 report. He wrote it carefully, with everything he knew. It took him the whole morning.

> ***Phishing (Q2 2026)***
> *In Q2, the SOC triaged 612 user-reported emails via the Report Phishing add-in, of which 187 (30.6%) were confirmed malicious. The most common lures were invoice fraud (41%), credential harvesting via spoofed Microsoft 365 login pages (33%) and gift-card BEC (9%). DMARC was moved from p=none to p=quarantine on 12 May, reducing spoofed inbound mail from our own domain by 94%. Mean time to triage fell from 46 to 11 minutes. Two credential compromises occurred (Marketing, 15 April; Sales, 3 June), both contained within 40 minutes, with no evidence of data exfiltration...*

It went on like that for 300 words. Every number was correct. He'd checked them twice.

He sent it to Marta at 12:10. She came to his desk at 12:25 with a printout and a yellow highlighter, and put the printout down in front of him.

"Who reads this?"

"The board."

"Who's on the board?"

Bilal thought. "The CEO. The Finance Director. Some non-executive directors. Priya presents it."

"Does the Finance Director know what DMARC is?"

"...No."

"Does she know what *p=quarantine* means? *Triaged? Credential harvesting? BEC? Exfiltration?*" Marta didn't wait for an answer. "Now: who else reads this report?"

"Ravi's team. Jess. The people who have to **do** something about it."

"So you have **two readers**," said Marta. "The board, who need to know three things: *Are we safer than last quarter? What's the biggest risk? What do you want from us?* And the engineers, who need the detail: which lures, which controls, which numbers. Your section is perfect for the engineers. The board will stop reading at *triaged*."

"So I write two sections?"

"You write **one** section, with **two layers**." She took the highlighter and drew a box around the space above his first sentence. "Here: three or four sentences for the board. No jargon. Business words: money, time, people, decisions. If a director reads only this box, they know everything they need. Then, below it, the detail, for anyone who wants it." She stood up. "Priya has a rule. The board reads the first paragraph of each section, the bold text, and the recommendations. Nothing else. Write for that."

He wrote the box in forty minutes, and threw away three versions. The fourth one said:

> ***Staff are now reporting phishing quickly, and we are catching most attacks before they cause harm.*** *In Q2, staff reported 612 suspicious emails, and the security team confirmed that 187 were real attacks, mostly attempts to trick Finance into paying fake invoices. Two staff accounts were taken over by attackers; both were recovered within 40 minutes, and no data was lost. **We recommend one decision from the board: approving MFA for the remaining 9% of accounts by September (estimated cost: £6,000).***

Marta read it standing up, and handed it back without a word. Then she came back, ten seconds later.

"*Two staff accounts were taken over.* Not *compromised*. Good." She paused. "And you asked them for something. Most analysts forget that the board can **decide** things. That's why it's there."

> **Big question for you:** Bilal's first version was accurate, detailed and correct, and almost useless to the people it was written for. Why do experts so often write for **themselves** instead of their readers? What does it take to write for someone who knows much less about your subject than you do, without making them feel stupid?

---

## Today's goals

By the end of today, you will be able to:

1. Describe the **structure** of a typical security report, and say who reads each part.
2. Write for **two readers** at once, using **layers**: the decision-maker first, the detail after.
3. Write an **executive summary** that answers the board's questions in plain, business-focused English.
4. Turn a **technical fact** into a **business consequence** (*the "so what" chain*).
5. Write clear **risk statements**: cause, event, impact.
6. Describe **numbers and trends** accurately: *rose by, fell to, doubled, a third of, compared with*.

---

## Part 1: Who reads a security report?

A security report is almost never read by **one** kind of reader. It's usually read by at least two, with very different needs.

| | **The executive** (board, CEO, director, client manager) | **The engineer** (IT team, developer, analyst) |
|---|---|---|
| **Knows** | the business: money, customers, law, reputation | the technology: systems, protocols, tools |
| **Wants to know** | *Are we safe? What's the biggest risk? What does it cost? What do you need from me?* | *What exactly is wrong? Where? How do I reproduce it? How do I fix it?* |
| **Reads** | the executive summary, the headings, bold text, recommendations | the findings, evidence, technical detail, appendices |
| **Time** | 2 to 5 minutes | as long as it takes to fix |
| **Hates** | jargon, long paragraphs, no conclusion | vagueness, missing evidence, exaggeration |

> **The principle:** *one document, two layers.* The top layer (executive summary, the first paragraph of each section, the headings) is for the executive. The lower layers (findings, evidence, appendices) are for the engineer. **Each reader should be able to stop as soon as they have what they need.**

This is the same idea as **BLUF** (Week 12) and the **subject line that tells the whole story** (Week 13), applied to a whole document.

---

## Part 2: The structure of a security report

Most security reports (penetration tests, audits, quarterly reports, incident reports) follow a similar structure. Names differ, but the logic is the same.

| Section | What it contains | Main reader |
|---|---|---|
| **Title page and document control** | title, organisation, date, version, author, **classification** (*Confidential*), distribution list | everyone |
| **1. Executive summary** | the overall position, the top risks in business terms, the key recommendations, and what's needed from the reader | **executive** |
| **2. Scope and methodology** | what was (and wasn't) tested or reviewed, when, how, and any **limitations** | both |
| **3. Summary of findings** | a table: each finding, its severity, its status | both |
| **4. Detailed findings** | one section per finding: title, severity, description, impact, evidence, recommendation (tomorrow) | **engineer** |
| **5. Recommendations / roadmap** | what to do, in what order, by whom, by when | both |
| **Appendices** | raw evidence, tool output, lists of hosts, glossary | **engineer** |

**Three things to notice:**

1. **The executive summary is written last, but read first.** You can't summarise findings you haven't written yet.
2. **Scope and limitations protect you.** *We tested the external website only; internal systems were out of scope.* If something goes wrong in an area you didn't test, this sentence matters. It's also honest: it tells the reader what the report **can't** tell them.
3. **Headings should say something.** A heading like *Phishing* tells the reader the topic. A heading like *Phishing: reports up, attacks caught earlier* tells them the **conclusion**. In reports for executives, use **message headings** where you can.

---

## Part 3: The executive summary

The **executive summary** is the most important page in the report. Many readers will read nothing else. It must stand **alone**: someone who reads only this page should understand the overall position and know what decisions are needed.

### What it answers

A good executive summary answers **five questions**, roughly in this order:

1. **What did we look at, and why?** (one sentence: the scope and purpose)
2. **What's the overall position?** (one sentence: the **verdict**)
3. **What are the most important risks, in business terms?** (two to four points)
4. **What do we recommend, and what will it cost?** (actions, owners, dates, money)
5. **What do we need from you?** (a decision, approval, budget, support)

Sometimes a sixth: **How does this compare with before?** (a trend: better, worse, the same)

### The verdict sentence

The **verdict** is the single sentence that tells the reader the overall answer. It's the hardest sentence in the report to write, and the most valuable.

| ❌ Not a verdict | ✅ A verdict |
|---|---|
| *This report presents the findings of the Q2 security review.* | *Northstar's security improved in Q2, but supplier access remains our most serious weakness.* |
| *Several vulnerabilities were identified.* | *The website is generally well protected; one serious flaw in the customer portal needs fixing within two weeks.* |
| *Phishing continues to be a threat.* | *Staff are now reporting phishing quickly, and we are catching most attacks before they cause harm.* |

A verdict is **specific**, **balanced** (good news and bad news, if both are true), and **honest**. It's not a description of the report; it's the report's **answer**.

### Language for executives

| Instead of (technical) | Write (business) |
|---|---|
| *credential compromise* | *an attacker took over a staff account* |
| *data exfiltration* | *data was stolen* / *copied out of the company* |
| *remote code execution* | *an attacker could take control of the server* |
| *lateral movement* | *the attacker could move from one system to others* |
| *MTTR fell from 46 to 11 minutes* | *we now deal with reported attacks in about 10 minutes, instead of 45* |
| *CVSS 9.8* | *a critical weakness* (and then: *what it means for us*) |
| *DMARC p=quarantine* | *emails pretending to come from our own address are now blocked* |

**Business words** executives understand: *cost, revenue, customers, contracts, fines, the regulator (the ICO), reputation, downtime, delay, legal risk, insurance, audit.*

### A model executive summary

> **Executive summary**
>
> This report reviews Northstar's information security from April to June 2026, based on SOC data, two internal reviews and an external penetration test of the customer portal.
>
> **Overall, our security improved in Q2, but access by suppliers remains our most serious weakness.**
>
> - **Phishing:** staff reported 612 suspicious emails, more than five times as many as in Q1, and attacks are now dealt with in minutes. Two staff accounts were taken over; both were recovered quickly, with no data lost.
> - **Supplier access:** two incidents this quarter involved supplier accounts that had no end date or no MFA. A similar weakness has caused serious breaches at other UK companies.
> - **Customer portal:** the penetration test found one high-risk flaw that could expose customer contact details. It will be fixed by 10 July.
>
> **We recommend:** (1) MFA for all remaining accounts by September (£6,000); (2) a new supplier access policy, with end dates and quarterly reviews, by August (no cost); (3) a re-test of the customer portal after the fix (£3,500).
>
> **Decision needed from the board:** approval of £9,500 for recommendations 1 and 3.

Notice: **under 200 words** (about 185, with the heading). A verdict in bold. Three risks, each in business terms. Recommendations with **costs and dates**. And the **decision** the board needs to make, at the end, impossible to miss.

---

## Part 4: The "so what" chain

Engineers think in **technical facts**. Executives think in **consequences**. Your job is to build the bridge: keep asking ***so what?*** until you reach something the executive cares about.

> **Fact:** *The VPN gateway runs version 7.2.3.*
> **So what?** *That version has a known critical flaw.*
> **So what?** *An attacker could take control of the gateway.*
> **So what?** *They could get into the internal network and reach customer data.*
> **So what?** *A breach of customer data could mean a fine from the ICO, lost contracts, and damage to our reputation.*

In the executive summary, you usually write **the last one or two** links of the chain. In the detailed finding (tomorrow), you write **all of them**, for the engineer.

**But don't overreach.** The chain must be **true** at every step, and you must keep the **certainty** honest (Week 15): *could*, *may*, *if*. If the gateway's admin page isn't reachable from the internet, the chain becomes much weaker, and you must say so. An executive who discovers that you exaggerated once will discount everything you say afterwards.

---

## Part 5: Risk statements

Boards think about **risk**. A clear, standard way to write a risk is the **cause → event → impact** statement:

> ***Because of** [cause], **there is a risk that** [event], **which could lead to** [impact].*

| Part | Question | Example |
|---|---|---|
| **Cause** | What's wrong now? | *supplier accounts have no end date and some have no MFA* |
| **Event** | What could happen? | *an attacker could use a forgotten supplier account to get into our network* |
| **Impact** | What would it mean for the business? | *theft of customer data, a reportable breach, and loss of customer trust* |

> ***Because** supplier accounts have no end date and some have no MFA, **there is a risk that** an attacker could use a forgotten account to get into our network, **which could lead to** the theft of customer data and a reportable breach.*

**Likelihood and impact.** Many organisations rate risks on two scales: **likelihood** (how probable?) and **impact** (how bad?). The words matter:

| Likelihood | Impact |
|---|---|
| *rare, unlikely, possible, likely, almost certain* | *minor, moderate, significant, major, severe* |

Use the organisation's own scale, and **use it consistently**: if *significant* means level 3 on page 2, it can't mean "quite big" on page 7.

---

## Part 6: Numbers and trends

Reports are full of numbers. Executives often remember the **comparison** more than the number itself.

### Describing change

| Pattern | Example |
|---|---|
| *rise / increase / grow **from** X **to** Y* | *Reports rose from 112 to 612.* |
| *rise **by** X* (the difference) | *Reports rose by 500.* |
| *fall / decrease / drop **from** X **to** Y* | *Triage time fell from 46 to 11 minutes.* |
| *double, triple, halve* | *Reports more than quintupled. Triage time fell by three-quarters.* |
| *a third of, a quarter of, most, almost all* | *Almost a third of reported emails were real attacks.* |
| ***compared with*** | *612 reports, compared with 112 in Q1.* |
| *remain / stay (the same)* | *The number of incidents remained at two.* |

**Careful:** *by* = the size of the change; *to* = the new number. *Rose by 10%* ≠ *rose to 10%*.

**Percentages or numbers?** For executives, **simple fractions and comparisons** often work better than exact percentages: *almost a third* is easier to remember than *30.6%*. In the detailed sections, give the exact figure.

**Percent vs percentage points:** if MFA coverage goes from 82% to 91%, it rose by **9 percentage points** (not 9%). It's a common mistake, and finance directors notice it.

### Precise adjectives and adverbs

| Too strong or vague | More precise |
|---|---|
| *a huge increase* | *a threefold increase* / *reports tripled* |
| *very dangerous* | *high risk* (on our scale) / *could allow an attacker to...* |
| *massive improvement* | *a significant improvement: triage time fell by three-quarters* |
| *catastrophic* | *severe* (and say what would happen) |
| *slightly worse* | *worse: 2 incidents, compared with 1 in Q1* |

---

## Summary (read twice)

- **Two readers:** the **executive** (*Are we safe? Biggest risk? Cost? What do you need from me?*) and the **engineer** (*What exactly? Where? How to fix?*). **One document, two layers**: each reader stops when they have what they need.
- **Structure:** title page and document control → **executive summary** → scope and methodology (with **limitations**) → summary of findings → detailed findings → recommendations → appendices. **Message headings** where you can.
- **Executive summary:** stands alone; written last, read first. Five questions: what we looked at; the **verdict**; top risks in business terms; recommendations with cost and dates; the **decision** needed.
- **"So what" chain:** technical fact → ... → business consequence. Every step true; certainty honest.
- **Risk statement:** *Because of [cause], there is a risk that [event], which could lead to [impact].* Use the organisation's likelihood and impact scale consistently.
- **Numbers:** *from... to*, *by*, *compared with*, *doubled, a third of*. Percent ≠ percentage points. Precise, not dramatic.

---

## Checklist: tick when done

- [ ] Found a real security report and labelled its sections with today's structure.
- [ ] Highlighted, in two colours, what's for the executive and what's for the engineer.
- [ ] Wrote three verdict sentences for three different situations.
- [ ] Built a five-step "so what" chain from a technical fact.
- [ ] Wrote two risk statements (cause, event, impact).
- [ ] Described three changes in numbers with *from... to*, *by* and *compared with*.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write the decision first.** Before you write any executive summary, write at the top of a blank page: *What do I want the reader to decide or do?* If the answer is "nothing", ask why they're reading it. If it's a decision, put it at the end of the summary, in bold, with a cost and a date. Then write the rest of the summary to **support** that decision. Like Bilal, most analysts forget that the board can decide things. The ones who remember are the ones who get budgets.

## Study tip

**Read the first page of five real reports.** Many national security agencies, regulators and security companies publish reports with executive summaries. Read **only** the first page of five of them. For each, find: the verdict sentence (if there is one), the top risks, and the recommendations. Notice which ones you understand in one minute, and which ones you don't. Copy the best verdict sentence into your phrase bank.

---

## Revision questions

1. Name the **two readers** of a security report, and give **two** questions each one wants answered.
2. Put these sections in the usual order: *detailed findings, executive summary, appendices, scope and methodology, recommendations, summary of findings.*
3. Why is the executive summary **written last** but **read first**?
4. Which is a **verdict**? (a) *This section covers access control.* (b) *Access control is mostly strong, but three former employees still have active accounts.* (c) *Several issues were found.*
5. Rewrite for a board: (a) *Lateral movement to the domain controller was achieved.* (b) *There was no evidence of data exfiltration.*
6. Write a **risk statement** (cause, event, impact) for: *staff reuse their work passwords on personal websites.*
7. MFA coverage rose from 82% to 91%. Which is correct: *rose by 9%* or *rose by 9 percentage points*? Why?

## Homework

1. **Label a real report.** Find a public security report. Label its sections. Find the executive summary. Does it have a verdict? A decision? Rewrite its first sentence as a verdict, if it doesn't have one.
2. **Two layers.** Take one paragraph of technical writing you've done (a ticket, a lab report, a bug report). Write a **three-sentence box** above it for an executive: no jargon, business terms, and one request.
3. **The chain.** Choose a vulnerability you know (Log4Shell, from Week 9, works well). Build a five-step "so what" chain, then write the last two steps as one sentence for a board.

---

## Connections: how today links to everything else

- **Week 9:** reading advisories and CVEs: the technical facts at the start of every chain.
- **Week 11:** cause, condition, effect, fix: the engineer's version of the risk statement.
- **Week 12:** BLUF, topic sentences and plain English: the executive summary is BLUF for a whole document.
- **Week 15:** summaries, and keeping the certainty.
- **Tomorrow:** writing one detailed finding, for the engineer and the executive.
- **Week 20:** presenting to the board: the executive summary, spoken.
- **Week 24:** the capstone: an incident report and a board briefing.

## End of English, Chapter 81

At 17:00, Bilal sent the finished section to Priya: the box for the board, and under it, his original 300 words, slightly tidied, under the heading ***Detail for the security and IT teams***.

Priya replied at 17:40.

> *Good. Two changes. (1) Put the box in the executive summary too, as one bullet point. (2) Change "approving MFA for the remaining 9% of accounts" to "approving £6,000 for MFA on the remaining 9% of accounts". Boards approve money, not technology. P.*

He made the changes. Then he sat and looked at the second one for a long time. *Boards approve money, not technology.* He wrote it on an index card.

Kev, on his way out, read the card over his shoulder. "That's the truest thing I've seen on your desk," he said. "Fifteen years I've been asking for things. I always asked for the technology."

"What happened?"

"Nothing," said Kev. "Nothing ever happened." He put on his coat. "I'm going to ask for money next time. See what happens."

---

## A word for you before you sleep

Today you started Part 3, and the English of trust. You learned that a security report has two readers who need very different things, and that the most important page is the one that a busy person reads in two minutes: the verdict, the risks in business terms, and the decision. Being technically right is necessary, but it isn't enough. The people who change things are the ones who can explain why it matters, in the language of the person who decides. Tomorrow: one finding, written so well that both readers trust it.

---

## Notes (hard words explained)

- **Board (of directors):** the group of people who are responsible for the overall direction of a company. **Non-executive directors** are board members who don't work in the company day to day.
- **Executive summary:** the short section at the start of a report that gives busy, senior readers the main conclusions and recommendations.
- **Verdict:** a final judgement or conclusion. (Originally, the decision of a court.)
- **Document control:** the information at the start of a formal document about its version, author, date, classification and who it's sent to.
- **Classification:** a label that says how sensitive a document is (*Public, Internal, Confidential*).
- **Scope:** what a test or review covers. **Out of scope:** not covered.
- **Methodology:** the methods used to do a test or review.
- **Limitation:** something that limits what a report can show (time, access, systems not tested).
- **Triage:** to check and sort incoming alerts or reports by how urgent they are.
- **BEC (business email compromise):** fraud where an attacker uses or imitates a business email account to trick staff into paying money or sharing information.
- **DMARC:** an email standard that helps receiving servers reject or quarantine emails pretending to come from your domain.
- **Lateral movement:** an attacker moving from one compromised system to others inside a network.
- **Percentage point:** the simple difference between two percentages (82% → 91% = 9 percentage points).
- **Overreach:** to try to claim more than you can support or prove.
- **Discount (verb):** to consider something less important or less true than it seems.
