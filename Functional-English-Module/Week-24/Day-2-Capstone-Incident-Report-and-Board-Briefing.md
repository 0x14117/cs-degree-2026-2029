# English Week 24, Day 2: The Capstone: the Incident Report and the Board Briefing

**Type:** Capstone project (marked /10; it counts in your final mark out of 70)
**Time:** about 4 hours (you can split it over two sessions)
**You need:** your notebook, your final grammar card, the final polish checklist, a laptop, your phone (to record yourself), a timer, and these lessons open: Week 17 (reports), Week 20 (presentations), Week 22 (the post-incident review) and Week 23 (editing)

---

## Yesterday, today, tomorrow

- **Yesterday:** the whole course on three pages, 30 quick-fire questions, your weak spots, and your **final grammar card**. Kev said the same sentence as on Bilal's first day, and Bilal understood every word.
- **Today:** the **capstone**: everything you've learned, in one real piece of work. You'll write the **full incident report** on the Leeds incident for the board, plan and rehearse a **10-minute board briefing**, and prepare for the **questions**.
- **Tomorrow:** a full practice final.

## Our story: The rehearsal (English, Chapter 117)

On Tuesday afternoon, Priya booked the boardroom on the fifth floor for an hour. "So you know what the room feels like," she said. "It's bigger than you think. And the chairs are better than ours."

It was bigger than he thought. A long table, pale wood, fourteen chairs, a screen at one end, and a window that looked over the river. Priya sat in the middle of one side, where the CEO would sit. Fraser sat next to her, in a borrowed tie, as Helen Marsh. Marta sat at the end with a notebook. Kev sat at the back by the door, with a stopwatch on his phone, looking as if he'd been told to behave.

Bilal stood at the end of the table with his clicker, and began.

He was good for four minutes. The opening was word for word, the way he'd rehearsed it: one sentence on what happened, one on where things stand now, one on what he needed from the board. Then he reached the timeline slide, and he slowed down. He explained the VPN login, and the scanning, and the outbound traffic at 03:40, and the backup at 23:00, and the encryption, and the phone call at 15:03, and...

"Time," said Kev, from the back.

Bilal looked at him.

"Not the end. Halfway. You're at seven minutes and you're still on Friday afternoon."

He finished at thirteen minutes and twenty seconds.

There was a short silence. Then Priya spoke, not unkindly.

"Everything you said was true," she said. "And about half of it is for us, not for them." She turned his printed slides towards him and tapped the timeline. "What does the board need to know about Thursday night?"

He thought. "That the attacker got in through a supplier account with no MFA. At 02:14."

"Good. That's one sentence. What else?"

"That some data may have been copied. We don't know what."

"That's two. And Friday?"

"Ransomware on Friday afternoon. A member of staff spotted it within minutes, and the server was cut off twenty-one minutes after it started. Restored by Sunday night. No ransom."

"Three sentences," said Priya. "That's your timeline slide. The rest goes in the appendix, for anyone who wants it." She leaned back. "Boards don't need to understand an attack. They need to understand a **decision**. What decision do you want from them?"

He told her: two things. Supplier security requirements in every contract. And money for a second, offline copy of the backups.

"Then that's the middle of your talk. Not the end. If they only remember one slide, it should be that one."

Then Fraser cleared his throat, put on his Helen Marsh voice, and asked: "*And why didn't we just pay them?*"

Bilal answered in twenty-five seconds. Answer first, three reasons, and back to the backups. Fraser, as Helen, nodded slowly and wrote something down, which was exactly what Helen Marsh did.

Then Priya asked a question that wasn't on any of the forty cards.

"How much did this cost us?"

He didn't know. He opened his mouth to guess, and closed it again.

"I don't have the full figure," he said. "I know the overtime and the external forensics, about eighteen and a half thousand pounds. I don't yet have the cost of the lost working time. I'll confirm the total by Thursday morning."

Priya looked at him for a moment. Then she wrote something down too.

As they were leaving, the door opened, and Ravi Patel came in. He'd heard about the rehearsal.

"Bilal," he said. "On Thursday. If they ask about the exception, use my name. I approved it. I'd rather they heard it from you than guessed."

Bilal didn't answer straight away.

"Thank you," he said. "But it's going in as *the infrastructure manager approved it, as the process allowed*. Because the process didn't have an end date. That's the part they need to fix." He paused. "And if they ask who, you'll be in the room. You can tell them yourself, if you want to."

Ravi looked at him for a long moment, then at Priya, who said nothing at all.

"I'll be in the room," said Ravi.

> **Big question for you:** Priya said that boards don't need to understand an attack; they need to understand a decision. Do you agree? What is lost when a technical story is cut to three sentences, and what is gained? And when Bilal didn't know the answer to the cost question, why was *I'll confirm by Thursday morning* better than a guess?

---

## What the capstone is

You'll produce **three things**, as if you were Bilal, for the Northstar board on **Thursday 26 November**:

1. **The incident report** (Task 1 and Task 2): **800 to 1,100 words**, not counting the timeline appendix and the actions table. For the board: senior, non-technical, busy, and responsible for money and risk.
2. **The board briefing** (Task 3 and Task 4): **10 minutes** (between 9 and 11), with **no more than six slides**, recorded.
3. **The questions** (Task 5): prepared answers to **eight** hard board questions, recorded.

Then you'll **edit** everything to excellent (Task 6) and give yourself a mark out of **10**. Your capstone mark is part of your **final mark out of 70**.

> **Two rules for the whole capstone:** *Clear is better than clever.* And *Boards approve decisions, not technology.*

### The fact pack (fictional): the Leeds incident, as of Tuesday 24 November

**Systems and people (roles):** Leeds file server *LDS-FS-01*; Harbourline Facilities (a supplier) and its shared account *hb-leeds*; the infrastructure manager; SOC analysts; the on-site engineer; the Head of Security; the Leeds office manager; about **40** Leeds staff. Northstar has about **240** staff in total.

**Background:**
- **7 July:** the board approved funding to extend MFA. Supplier accounts were included.
- **9 July:** MFA enabled for supplier accounts. Harbourline's three engineers shared one account and one phone, so the infrastructure manager approved a **30-day MFA exception**, as the process allowed. The end date (8 August) was written only in the ticket; the process had **no end-date field** and **no reminder**.
- **14 July:** a SOC analyst **excluded** supplier accounts from the *unusual login location* alert, because *hb-leeds* caused false alerts almost every day.
- *hb-leeds* could reach **all** Leeds file shares, not only the Facilities share.
- **September:** backups restore-tested (quarterly rule). One of Harbourline's engineers' email accounts was compromised; the *hb-leeds* password had been in an email in that account (Harbourline told us on 20 October).

**The incident (all times BST):**

| When | What |
|---|---|
| Thu 15 Oct, 02:14 | VPN login with *hb-leeds* from 203.0.113.45. No MFA, no alert. |
| Thu 15 Oct, 02:20–03:05 | Internal network scanning. |
| Thu 15 Oct, 03:40–04:10 | About **2.1 GB** sent from LDS-FS-01 to 198.51.100.23 (Finance and Projects shares). **Content not yet known.** |
| Thu 15 Oct, 23:00 | Nightly backup completed. |
| Fri 16 Oct, ~14:58 | Ransomware began encrypting files on the Leeds shares. |
| Fri 16 Oct, 15:03 | Leeds office manager rang the help desk. |
| Fri 16 Oct, 15:11 | SIEM alert: mass file changes. |
| Fri 16 Oct, 15:19 | On-site engineer disconnected LDS-FS-01. |
| Fri 16 Oct, 15:22 | *hb-leeds* disabled. |
| Fri 16 Oct, 15:40 | Major incident declared. |
| Fri 16 Oct, 16:30 | Ransom note found. **No payment** (policy). |
| Sat 17 Oct, 08:00 – Sun 18 Oct, 21:00 | Restore from Thursday's 23:00 backup, completed and checked. |
| Mon 19 Oct, 09:00 | Leeds staff working normally. About **one working day** (Friday) of changes lost. |
| Mon 19 Oct, 13:30 | Reported to the **ICO** as a precaution (within 72 hours). |

**Not found:** no evidence of access to Liverpool systems; the attacker did not reach the backups; a phishing click by Leeds staff on Wed 14 Oct was **blocked** and is **unrelated**.

**Cost so far (fictional):** overtime and weekend work about **£7,000**; external forensic support about **£11,500**; total about **£18,500**, plus about 40 staff-days of lost work (not yet costed).

**Actions from the post-incident review (status on 24 November):**

| # | Action | Owner (role) | Due | Status |
|---|---|---|---|---|
| 1 | Mandatory end-date field, reminder 7 days before, automatic expiry, for all exceptions | Infrastructure manager | 30 Oct | **Done.** 19 open exceptions reviewed (6 were over a year old): 11 closed, 8 now have end dates. |
| 2 | Every alert exclusion has an owner, a reason and an end date; monthly review | SOC lead | 30 Oct | **Done.** 41 exclusions reviewed; 9 removed; 4 real alerts detected since. |
| 3 | Individual supplier accounts with MFA; no shared accounts | Supplier relationship manager | 13 Nov | **Done.** Harbourline: 3 accounts, 3 phones. |
| 4 | Supplier accounts limited to the shares they need (least access) | Infrastructure manager | 13 Nov | **Done** (20 Nov, one week late). |
| 5 | Forensic review of the 2.1 GB; update to the ICO | Head of Security | 27 Nov | **In progress.** |

**Decisions you will ask the board for:**
- **(a)** Approve **supplier security requirements** (individual accounts, MFA, notifying us of compromises within 24 hours) in **every supplier contract**, from each contract's next renewal, and for all new contracts from 1 January 2027.
- **(b)** Approve about **£15,000** (one-off) and about **£4,000 a year** for a **second, offline copy** of critical backups that an attacker cannot change or delete. (This time, the attacker did not reach the backups. Next time, they might.)

---

## Task 1: Plan the report (30 minutes)

1. At the top of a page, write: **Reader:** *the board*. **They need to:** *understand what happened, trust that it is under control, and make two decisions.*
2. **Sort the facts into three piles** (Day 1): *What happened? Are we safe now? What do we need from you?*
3. Decide what goes in the **body** and what goes in the **appendix**. (Priya: *three sentences for the timeline*. The full table goes in the appendix.)
4. Plan these sections, with a **message heading** for each (a heading that says something, not just a label: Week 17):

| Section | What goes in it | About how many words |
|---|---|---|
| Document control | title, author, date, version, *Confidential* | — |
| **1. Executive summary** | what happened → where we are now → what's still unknown → two decisions | 150–200 |
| **2. What happened** | three to five sentences; the attacker's route; Friday's response | 120–160 |
| **3. Impact** | people, time, data (possible), money; what was **not** affected | 100–140 |
| **4. Why it happened** | three contributing factors, **blameless**, each with *why it made sense at the time* | 150–200 |
| **5. What went well** | detection by a person, fast isolation, tested backups, the no-payment decision, ICO on time | 60–100 |
| **6. Why we did not pay** | Helen Marsh's question, answered before she asks it | 80–120 |
| **7. What we have done** | the actions table (not counted) + one or two sentences | 40–60 |
| **8. What we still don't know** | the 2.1 GB; the ICO; the costs | 50–80 |
| **9. Decisions for the board** | (a) and (b), with cost, benefit and risk if not approved | 100–150 |
| Appendix | the full timeline | — |

---

## Task 2: Write the report (90 minutes)

Write the report: **800 to 1,100 words** (not counting the document control, the actions table and the appendix).

Your report must:
- put the **most important point first**, in the executive summary and in every section;
- be **blameless**: roles, not names; conditions, not faults; no *human error* (Week 22);
- match **certainty to evidence**: *may have been copied*, not *was stolen*; *no evidence of*, not *no access* (Weeks 18 and 22);
- be **precise**: dates, times, numbers, money (Week 23);
- use at least **two** conditionals that explain the contributing factors (*Had the exception process included an end date, ...*);
- put **risks in business terms** (Week 17): *Because..., there is a risk that..., which could lead to...*;
- ask for **two decisions**, each with **cost**, **benefit**, and the **risk if not approved**;
- end every action with an **owner** (role) and a **date**.

---

## Task 3: Plan the board briefing (30 minutes)

You have **10 minutes** (between 9 and 11) and **no more than six slides**. Plan it **on one card** (Week 20).

1. **Key message** in one sentence. Write the **last sentence first**.
2. Suggested shape:

| Time | Slide | What you say |
|---|---|---|
| 0:00–1:00 | 1. Headline: *Leeds ransomware: contained, restored, and two decisions needed* | **Opening, word for word:** what happened (one sentence), where we are now (one sentence), what you need (one sentence). Roadmap. |
| 1:00–2:30 | 2. *How they got in: one supplier account with no MFA* | Priya's three sentences. One simple diagram. |
| 2:30–4:00 | 3. *Impact: 40 staff, 54 hours, one day lost, data possibly copied* | Human numbers. What was **not** affected. |
| 4:00–5:30 | 4. *Why: three temporary decisions with no end date* | Contributing factors, blameless. *Nobody's fault, and everybody's. Mostly the form's.* (Choose whether to use it.) |
| 5:30–8:00 | 5. *Two decisions we need from you today* | **The most important slide.** Cost, benefit, risk if not approved. Spend the most time here. |
| 8:00–9:30 | 6. *Done, in progress, still unknown* | Actions; the 2.1 GB; the ICO. |
| 9:30–10:00 | (back to slide 5) | **Close, word for word:** summary, **call to action**, and Hira's question: *Is there anything else you think we should know?* |

3. Slides: **headline titles**, under 20 words each, one idea, big and simple. Pass the **Marta test**: could someone understand the slide in **five seconds**?
4. Write the **opening** and the **close** word for word. Everything else on **keyword cards**.

---

## Task 4: Rehearse and record (40 minutes)

1. **Rehearse aloud three times** (Week 20). Fix **one** thing each time. Time each one.
2. On the third time, **record** it (video if you can; look at the camera). Write down the time.
3. **Listen** once for **content**: answer first? decisions clear? blameless? certainty right? Under 11 minutes?
4. **Listen** once for **sound**: chunks and pauses, stress on the key words, a **fall** at the end of statements, *v / w*, *s*-clusters, and your speed (130–150 words a minute).
5. Record it once more, with one thing better.

---

## Task 5: The questions (30 minutes)

Boards always ask questions, and the questions are often harder than the talk. Prepare and **record** an answer to each of these. Use **LRAC** (Listen, Rephrase if needed, Answer first, Check). **30 to 60 seconds** each.

1. *Why didn't we just pay them? Wouldn't it have been quicker?* (Helen Marsh)
2. *So whose fault was it?*
3. *How sure are you that no customer data was taken?*
4. *Couldn't this happen again tomorrow?*
5. *What did this cost us?*
6. *Why should we spend £15,000 on backups, when the backups worked?*
7. *Why did it take eight minutes from the first phone call to the alert?*
8. A question you don't understand, spoken quickly. (Ask a friend to make one up, or play a fast podcast and pretend it's a question.) Practise: *Sorry, could you say that again?* / *Just to check, are you asking...?*

For each: which **pile** is it in (Day 1)? Answer **first**, then the reason. Don't guess: *I don't know yet; I'll confirm by...* is a strong answer. Don't argue; find the **worry** behind the question (Week 20).

---

## Task 6: Edit to excellent (30 minutes)

1. Take the report through the **eight passes** of the final polish checklist (Week 23). Keep an **edit log**.
2. Do your **most important pass** twice.
3. **Read the executive summary aloud.** Any sentence that's hard to say: rewrite it.
4. Count the words. Check every number, date and time against the fact pack.
5. **Wait an hour.** Read it once more, as Helen Marsh.

---

## Capstone self-mark (out of 10)

Mark honestly. This mark goes into your final mark out of 70.

**The report (6 marks)**

| | 0 | 1 |
|---|---|---|
| **Executive summary** | missing, too long, or the decisions are not in it | 150–200 words; stands alone; what happened, where we are now, what's unknown, two decisions |
| **Accurate and precise** | facts wrong or vague (*soon, a lot, recently*) | all facts match the fact pack; dates, times, numbers and money exact or honestly rounded |
| **Blameless** | a name, a blame word, *human error*, or *should have* about a person | roles, not names; three contributing factors, each with *why it made sense at the time* |
| **Certainty** | *was stolen*, *no access*, *100%*, *proves* | *may have been copied*; *no evidence of*; facts stated plainly; correct modals and conditionals |
| **Decisions and actions** | vague; no cost or risk | two clear decisions with cost, benefit and risk if not approved; every action with an owner and a date |
| **Language** | many errors from your **final card**; translated forms | edited in eight passes with an edit log; natural chunks; 800–1,100 words |

**The briefing and questions (4 marks)**

| | 0 | 1 |
|---|---|---|
| **Structure and time** | no clear opening or close; under 9 or over 11 minutes | opening and close word for word; roadmap; decisions slide in the middle; 9–11 minutes; six slides at most |
| **Delivery** | read from slides or notes; flat; too fast | chunks, pauses, stress, falling tone; eye contact or camera; about 130–150 words a minute |
| **Questions** | guessed, argued, or avoided *whose fault* and *why not pay* | all eight recorded; answer first; calm; *I'll confirm by...* when you don't know; LRAC |
| **Improvement** | recorded once | recorded at least twice, with one clear improvement each time |

**My capstone mark: ____ / 10.** Write it in [PROGRESS.md](../PROGRESS.md), in the Week 24 row, and keep it for Day 4.

---

## Checklist: tick when done

- [ ] Planned the report on one page: reader, three piles, message headings (Task 1).
- [ ] Wrote the full report: 800–1,100 words, plus the actions table and the timeline appendix (Task 2).
- [ ] Planned the briefing on one card, with no more than six headline slides (Task 3).
- [ ] Rehearsed three times and recorded it at least twice (Task 4).
- [ ] Recorded answers to all eight board questions (Task 5).
- [ ] Edited the report in eight passes, with an edit log, and read it as Helen Marsh (Task 6).
- [ ] Gave myself a capstone mark out of 10.

## Skill tip

**Put the decision in the middle, not at the end.** People often save the request for the last slide, after ten minutes of background. But attention is highest at the start, and by the end, people are thinking about their next meeting. Say the decision in your **opening sentence** (*and I'll ask you for two decisions*), give it the **most time** in the **middle**, and **repeat** it in the close. If they only remember one slide, make it that one.

## Study tip

**Keep this capstone as a portfolio piece.** Change the company name and any details that might identify a real organisation, and keep the report and the recording. In an interview, *Tell me about a piece of writing you're proud of* or *Tell me about a time you presented to senior people* is a common question. A real document and a real recording, with a story about how you made them better, are a far stronger answer than *I'm good at communication*.

---

## Connections: how today links to everything else

- **Weeks 4 and 22:** the timeline and the blameless review.
- **Weeks 5 and 6:** status, risk, careful promises.
- **Week 12:** BLUF and plain English.
- **Week 17:** the executive summary, risk statements and recommendations.
- **Week 18:** hedging and calibrated certainty.
- **Week 19:** answering in a meeting; *Sorry, could you say that again?*
- **Week 20:** presentations, explaining to non-technical people, LRAC.
- **Week 23:** editing to excellent.
- **Day 4:** your capstone mark becomes part of the final.

## End of English, Chapter 117

That evening, Bilal cut the briefing from thirteen minutes to nine minutes and forty seconds. He did it the way Marta had taught him to cut a report: not by speaking faster, but by deciding what the board didn't need. The scanning between 02:20 and 03:05 went to the appendix. The IP addresses went to the appendix. The name of the ransomware went to the appendix. Owen's cable stayed, in one sentence, because it was a good story and it took four seconds.

He moved the decisions slide to the middle. He rehearsed it three times in his room, to the wardrobe, with a stopwatch. His flatmate knocked on the wall once, and then, the third time, didn't.

At 22:15 he emailed the finance team, politely, with a clear subject line and one question: *the cost of 40 staff-days of lost work, by Thursday 08:00, if possible*. At 22:31, someone replied. *About £9,600. Rough, but defensible. Good luck on Thursday.* He didn't know who they were.

He added it to the report: ***Total cost so far: about £28,100** (about £18,500 in overtime and external support, and about £9,600 in lost working time).* Then he read the sentence aloud, to check that it was easy to say. It was.

Last of all, he took a new index card and wrote the last sentence of his talk on it, the one he'd written first:

> *That's everything from me. I've asked for two decisions today. Before I take your questions: is there anything else you think we should know?*

He put the card in his shirt pocket. His only good shirt. He'd iron it on Wednesday.

---

## A word for you before you sleep

Today you did the hardest single piece of work in this course: a full report and a ten-minute briefing for the most senior readers and listeners in an organisation, on a difficult subject, with real uncertainty, and with people's reputations in it. You used everything: past tenses for what happened, the present perfect for where things stand, modals for what's still unknown, conditionals for why, blameless language for who, plain English for the board, and editing to make it excellent. In the story, Bilal learned that a board doesn't need to understand an attack, but it does need to understand a decision. Tomorrow: the practice final.

---

## Notes (hard words explained)

- **Clicker:** a small remote control for moving through presentation slides.
- **Appendix (plural: appendices):** extra information at the end of a document, for readers who want the detail.
- **Offline backup:** a copy of data that is not connected to the network, so an attacker on the network can't change or delete it. (Some backups are **immutable**: they can't be changed for a fixed period.)
- **One-off (cost):** paid once, not every year.
- **Defensible:** that can be explained and supported with reasons if someone questions it.
- **Portfolio:** a collection of your best work, to show to employers.
- **Least access (least privilege):** giving each account only the access it needs, and no more.
