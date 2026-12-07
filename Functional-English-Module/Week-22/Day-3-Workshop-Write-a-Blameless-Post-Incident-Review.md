# English Week 22, Day 3: Workshop: Write a Blameless Post-Incident Review

**Type:** Workshop (practical)
**Time:** about 2 hours 15 minutes
**You need:** your English notebook, two highlighters, a timer, a laptop, your phone (to record yourself), and Days 1 and 2 open

---

## Yesterday, today, tomorrow

- **Yesterday:** the **third conditional**, **mixed conditionals**, **modal perfects** (*should have, could have, may have, must have, can't have*), formal **inversion** (*Had the alert fired...*), **hindsight bias**, and **blameless** language. In the meeting, Kev blamed Ravi, and then found his own name on the same chain.
- **Today:** the workshop. You'll repair a blaming draft, build a timeline from witness statements, write contributing factors with the right modals, write a complete **blameless post-incident review** of the Leeds incident, and give a two-minute spoken summary.
- **Tomorrow:** 20 practice exercises.

## Our story: Roles, not names (English, Chapter 108)

On Monday, Bilal gave Marta his first draft of the post-incident review. It was six pages long. He was proud of the timeline: every event to the minute, every source referenced.

Marta read it in silence. She used the red pen eleven times. Then she turned the pages back to the beginning and laid them in a row on the desk.

"Page three," she said. "*Ravi approved a 30-day exception.* Page four: *Kev added an exclusion to the alert rule.* Page five: *Owen heroically pulled the network cable.*" She looked at him. "Priya said no names with *should have*. You haven't written *should have*. Well done. But you've written the names."

"But they're true. Ravi did approve it."

"Yes. And who's going to read this?"

Bilal thought. "Priya. The IT team. Maybe the board."

"And in a year? When someone new joins and reads the incident archive? They'll read *Ravi approved* and they'll think: *so it was Ravi*." Marta tapped page five. "And *heroically*. Owen did a good thing. But if you name the hero, you also make it clear who wasn't one." She picked up her pen. "Roles, not names. *The infrastructure manager approved an exception, as the process allowed.* *A SOC analyst added an exclusion to reduce false alerts.* *The on-site engineer disconnected the server.* The facts don't change. The blame does."

"Doesn't that hide who did what?"

"No. Everyone in the room knows who did what. Priya has the names in the incident log, and nothing is hidden from anyone who needs it. The review isn't a list of who. It's a list of **why**." She handed the pages back. "And one more thing. *The attacker must have exfiltrated the Finance data.* Must have? What's the evidence?"

"There was 2.1 gigabytes of outbound traffic from the file server at 03:40 on Thursday."

"To where?"

"An address we don't recognise."

"And what was in it?"

Bilal hesitated. "We don't know."

"Then it's *may have*. Not *must have*." Marta's voice was gentle. "Two words. The Information Commissioner's Office will read this sentence. So will Legal. So might lawyers for anyone whose data was in that share. *Must* means *we're sure*. We're not."

He rewrote it that evening. Four pages, not six. No names. No heroes. Seven *may haves*, two *must haves* (each with the evidence beside it), and one sentence he'd copied from his notebook, from Kev:

> *Every exception and alert exclusion will have an end date. If it hasn't got an end date, it isn't temporary.*

> **Big question for you:** Marta said that naming the hero also makes it clear who wasn't one. Do you agree? Is it possible to thank people for what they did in an incident without creating heroes and villains? How would you want your own actions to be described in a report that people will read for years?

---

## How to work today

1. **Facts first**, with times and sources. Separate what you **know** from what you **think**.
2. **Roles, not names.** No *should have* about people. No *human error*.
3. **Why did it make sense at the time?** For every decision in the chain.
4. **Match the modal to the evidence:** *must have* (strong evidence), *may have* (possible), *can't have* (ruled out).
5. **Actions** must be specific: what, who (role), by when.

### The fact pack: the Leeds incident (fictional)

**Systems and people (roles):** Leeds file server *LDS-FS-01*; Harbourline Facilities (a supplier) and its shared account *hb-leeds*; the infrastructure manager; SOC analysts; the on-site engineer; the Head of Security; the Leeds office manager.

**Background:**
- **7 July:** the board approved funding to extend MFA. Supplier accounts were part of the plan.
- **9 July:** MFA was enabled for supplier accounts. Harbourline said three engineers shared one account and one phone. The infrastructure manager approved a **30-day MFA exception** for *hb-leeds*. The end date was written in the ticket; the exception process has **no end-date field** and **no reminder**.
- **14 July:** a SOC analyst added an **exclusion** to the *unusual login location* alert, for supplier accounts, because *hb-leeds* triggered false alerts almost every day (logins from Manchester and Leeds).
- *hb-leeds* had access to **all** Leeds file shares, not only the Facilities share.
- **September:** backups were restore-tested by someone who hadn't set them up (quarterly rule).
- **20 October:** Harbourline said that one of its engineers' email accounts had been compromised in September, and that the *hb-leeds* password had been in an email in that account.

**Timeline (all times BST):**

| Date and time | Event | Source |
|---|---|---|
| Wed 14 Oct, 11:52 | Leeds office manager clicked a link in a phishing email (parcel). The link was **blocked** by the web filter. Nothing was downloaded. | proxy log; statement |
| Thu 15 Oct, 02:14 | VPN login, *hb-leeds*, from 203.0.113.45 (never seen before). First attempt succeeded. No MFA. No alert. | VPN log |
| Thu 15 Oct, 02:20–03:05 | Internal network scanning from the VPN session. | firewall log |
| Thu 15 Oct, 03:40–04:10 | About 2.1 GB sent from LDS-FS-01 to 198.51.100.23. Content unknown. | firewall log |
| Thu 15 Oct, 23:00 | Nightly backup of LDS-FS-01 completed. | backup log |
| Fri 16 Oct, ~14:58 | Files on Leeds shares began to be renamed *.lck* (encrypted). | file server log |
| Fri 16 Oct, ~15:00 | Leeds office manager noticed renamed files. | statement |
| Fri 16 Oct, 15:03 | Leeds office manager rang the help desk; told to unplug her laptop. | statement; help desk ticket |
| Fri 16 Oct, 15:11 | SIEM alert: mass file changes on LDS-FS-01. | SIEM |
| Fri 16 Oct, 15:19 | On-site engineer physically disconnected LDS-FS-01 (remote isolation too slow). | statement; switch log |
| Fri 16 Oct, 15:22 | *hb-leeds* disabled. | directory log |
| Fri 16 Oct, 15:40 | Major incident declared. | incident log |
| Fri 16 Oct, 16:30 | Ransom note found (*README_RESTORE.txt*). Decision: no payment (policy). | incident log |
| Sat 17 Oct, 08:00 | Restore from Thursday 23:00 backup began. | backup log |
| Sun 18 Oct, 21:00 | Restore completed and checked. | backup log |
| Mon 19 Oct, 09:00 | Leeds staff (about 40) working normally. Friday's changes lost. | Leeds office manager |
| Mon 19 Oct, 13:30 | Reported to the Information Commissioner's Office (ICO) as a precaution, within 72 hours, because personal data **may have** been copied. | Legal |

**Impact:** about 40 staff without file shares for about two and a half working days (Fri afternoon, plus the weekend; back Mon 09:00); about one working day of changes lost (Friday); possible copying of about 2.1 GB from the Finance and Projects shares (content unknown); no ransom paid; no evidence of access to Liverpool systems.

---

## Task 1: Repair a blaming draft (15 minutes)

Read this first draft of the summary. Highlight every problem: **blame**, **names**, **judgement words**, **wrong certainty**, **hindsight**, **vague causes**. Find at least **ten**.

> *On 16 October, Leeds was hit by a ransomware attack because Ravi stupidly gave Harbourline an MFA exception and then forgot about it, and Kev turned off the alert that would have caught it. Obviously, an exception should never have been given to a shared account. The attacker must have stolen all the Finance data. Diane also clicked a phishing link, which didn't help. Luckily, Owen heroically saved the day by pulling the cable out. The root cause was human error. Everyone involved should have known better.*

Then rewrite it as a blameless **summary** of 80 to 110 words.

---

## Task 2: Witness statements to timeline (20 minutes)

Here are notes from three short interviews. Write each one as **three or four sentences of reported speech** (neutral verbs, dates instead of *yesterday*, correct backshift), as you would in a statement.

**(a) The on-site engineer, Monday 19 October:**
> *"I was in the server room when Kev rang. He said: 'Isolate LDS-FS-01 now.' I tried the remote shutdown on the switch, but it was taking ages, maybe two minutes, and the file count was still going up. So I just pulled the cable. That was about quarter past three. I'd do it again."*

**(b) The Harbourline engineer (by phone), Tuesday 20 October:**
> *"We've got three engineers and one work phone between us, so in July we asked for more time to set up separate accounts. We meant to do it in August, but we've been short-staffed. The password was on a card in the van. And one of our lads had his email hacked in September. We think the password was in an email in there. We're really sorry."*

**(c) A SOC analyst, Tuesday 20 October:**
> *"In July, the Harbourline account was setting off the unusual-location alert every day, sometimes twice. It was always them, logging in from Manchester and then Leeds. I excluded supplier accounts to stop the noise. I didn't put an end date on it. I didn't think about it again."*

**Check:** Did you use *said, explained, told* (not *admitted, claimed*)? Did you report Kev's instruction as *told him to isolate*? Is *"We're really sorry"* important enough to quote directly? (Discuss: does an apology belong in a blameless statement?)

---

## Task 3: Contributing factors (20 minutes)

Write **one or two sentences** for each contributing factor. For each one, use at least **one** of: a third conditional, *Had...* inversion, a mixed conditional, or a modal perfect. And for each one, include **why it made sense at the time**.

1. The MFA exception had no end date in the system.
2. *hb-leeds* was a shared account.
3. The alert rule excluded supplier accounts.
4. *hb-leeds* had access to all Leeds shares, not just the one it needed.
5. The password may have been exposed through the supplier's compromised email.

Then write **three** sentences about **what went well**, using third conditionals (*If the backups hadn't been tested in September, ...*).

Finally, write **two** sentences about what is **still unknown**, with correct modals (*may have, it is not yet known whether...*).

---

## Task 4: Write the post-incident review (40 minutes)

Write a complete **blameless post-incident review** of the Leeds incident (**550 to 750 words**, not counting the timeline table). Use this structure:

1. **Title and status** (*Post-incident review: ransomware on Leeds file server, 15–18 October 2026. Status: final draft. Names have been deliberately omitted; roles are used instead.*)
2. **Summary** (BLUF: what happened, impact, current status: 80 to 110 words, from Task 1)
3. **Impact** (people, data, time, money if known; what is still uncertain)
4. **Timeline** (a short table with the key 8 to 10 events)
5. **What went well** (from Task 3)
6. **Contributing factors** (from Task 3: why each made sense at the time, and how it contributed)
7. **What we don't know yet** (from Task 3)
8. **Actions** (at least **five**; each with **what**, **owner (role)** and **due date**)
9. **Lessons** (two or three sentences: what the organisation has learned)

**Before you finish, check:**
- [ ] No person's name. No *should have* about a person. No *human error*.
- [ ] Every *must have* has evidence beside it. Every uncertain claim uses *may / might have* or *it is not yet known*.
- [ ] Each decision in the chain has a *why it made sense at the time*.
- [ ] Every action has an owner (role) and a date. Every exception and exclusion action has an **end date**.
- [ ] Neutral reporting verbs. Dates and times, not *yesterday*.

---

## Task 5: The two-minute spoken summary (15 minutes)

Priya: *"The CEO has asked for a two-minute summary for tomorrow's leadership meeting. And she'll probably ask whose fault it was."*

1. **Prepare** a two-minute spoken summary: BLUF first (Week 12), the impact in human numbers (Week 20), two contributing factors, the three most important actions, and one sentence on what went well.
2. **Prepare** your answer to *"So whose fault was it?"* in about 30 seconds. Be honest, blameless and calm. Don't avoid the question; answer it.
3. **Record** both. Listen once for **content** (blameless? accurate? modals right?) and once for **sound** (stress, chunks, falling intonation, contractions like *we'd have*).
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 22, PIR summary + "whose fault", ___ min ___ s, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Repair** (Task 1) | few problems found | 6–9 problems; rewrite still names or judges someone | 10+ problems; a blameless 80–110-word summary with correct certainty |
| **Reported speech** (Task 2) | many grammar errors; judging verbs | mostly correct; one or two backshift or verb problems | three accurate statements: neutral verbs, correct backshift, dates, instruction reported correctly |
| **Contributing factors** (Task 3) | blaming; no conditionals | conditionals or modals used, but some wrong; *why it made sense* missing | five factors with *why it made sense*; correct third/mixed conditionals, inversion or modal perfects; what went well; what's unknown |
| **The review** (Task 4) | blaming or very incomplete | all sections, but names, wrong certainty, or vague actions | all nine sections; roles not names; certainty matches evidence; 5+ specific actions with owners and dates; 550–750 words |
| **Speaking** (Task 5) | not recorded | recorded once; over time, or avoided the *whose fault* question | recorded twice; ~2 minutes; BLUF; a calm, honest, blameless answer to *whose fault* |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Found 10+ problems in the blaming draft and rewrote the summary (Task 1).
- [ ] Wrote three witness statements in reported speech (Task 2).
- [ ] Wrote five contributing factors, what went well, and what's unknown (Task 3).
- [ ] Wrote the full blameless post-incident review and checked it (Task 4).
- [ ] Recorded my two-minute summary and my *whose fault* answer twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**Answer "whose fault?" with "what".** Senior people will often ask *Whose fault was it?* Don't refuse to answer, and don't give a name. Answer with **what** failed: *It wasn't one person's fault. Two reasonable decisions in July, an exception and an alert exclusion, were both meant to be temporary, and our process had no way to make them end. We've fixed that.* It's honest, it's specific, it shows you understand the cause, and it moves the conversation to the fix. Most leaders, once they hear that answer, stop looking for a name.

## Study tip

**Read real post-incident reviews.** Many technology companies publish their post-incident reviews (sometimes called *post-mortems* or *incident reports*) on their websites or engineering blogs. Read one a week. Notice the structure, the tone, how they avoid blaming people, the modals they use for uncertainty, and how specific their actions are. Copy three good sentences into your notebook each time. You'll be writing these for the rest of your career.

---

## Connections: how today links to everything else

- **Week 4:** building a timeline.
- **Week 11:** the passive: used honestly.
- **Week 12:** BLUF in the summary.
- **Week 14:** tickets: the *sources* of your timeline.
- **Week 17:** findings, conditions and recommendations: the same discipline.
- **Week 18:** hedging and calibrated certainty.
- **Week 20:** explaining to non-technical leaders; human numbers.
- **Days 1 and 2:** reported speech, conditionals, modal perfects, blameless language.
- **Week 24:** this incident is your capstone: the full report and the board briefing.

## End of English, Chapter 108

On Tuesday afternoon, Priya read the four pages at her desk while Bilal waited. She read slowly, and didn't speak until she'd finished.

"*Had the exception process included an end date, MFA would have been re-enabled on the eighth of August, and the login at 02:14 would have required a second factor,*" she read aloud. "Good sentence." She turned the page. "And this: *The decision to exclude supplier accounts from the alert was reasonable at the time: the alert was generating daily false positives, and the team had no other way to reduce them.*" She looked up. "Kev will read that."

"Is that OK?"

"It's more than OK." She put the pages down. "The CEO asked me this morning whose fault it was."

Bilal waited.

"I said: *Nobody's. And everybody's. Mostly the form's.*" She almost smiled. "She laughed. And then she asked how much an end-date field costs." Priya pushed the review back across the desk. "This goes to the leadership meeting tomorrow. With your name on it as author." She paused. "And in November, at your probation review, you'll take the full version of this to the board. Not four pages. The proper report. And ten minutes, in front of them, plus questions."

She turned back to her screen. Then, without looking up:

"Helen Marsh will be there. The Operations Director. She'll ask why we didn't pay."

Bilal remembered Helen Marsh: *Is it really necessary?* July. The MFA funding.

"I'll be ready," he said.

"I know," said Priya.

---

## A word for you before you sleep

Today you wrote a document that many people in security never learn to write well: a blameless review that tells the whole truth without destroying anyone. You turned blame into conditions, names into roles, *must have* into *may have* where the evidence demanded it, and regrets into specific actions with end dates. In the story, Bilal's review answered the CEO's question before she asked it: *Nobody's. And everybody's. Mostly the form's.* Tomorrow: 20 exercises.

---

## Notes (hard words explained)

- **Post-incident review (PIR) / post-mortem:** a document (and meeting) that explains what happened in an incident, why, and what will change.
- **Exfiltrate:** to copy data out of an organisation without permission.
- **Information Commissioner's Office (ICO):** the UK regulator for data protection. Serious personal data breaches must usually be reported to it within **72 hours** of becoming aware of them.
- **Omitted:** left out (deliberately).
- **Archive:** a collection of old records, kept for reference.
- **Heroically:** in a very brave way.
- **Short-staffed:** without enough workers.
- **Precaution:** something done to prevent a possible problem.
- **Second factor:** (MFA) the second proof of identity, such as a code on a phone.
