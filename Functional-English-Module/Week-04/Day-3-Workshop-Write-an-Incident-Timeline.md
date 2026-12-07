# English Week 4, Day 3: Workshop: Write an Incident Timeline

**Type:** Workshop (read evidence, sort, write, correct, speak)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, a pencil, a pen of a different colour, a timer, your phone (to record yourself). Optional: a spreadsheet or a document with a table.

---

## Yesterday, today, tomorrow

- **Yesterday:** the **past continuous** (*He **was looking** for his keys when he **found** the USB*), *when* and *while*, time words, and the **rules of an incident timeline**. The USB really was malicious. Priya: *"If you find a USB stick, don't plug it in."*
- **Today:** the workshop. You get **real-style evidence** (logs and interview notes), sort it, and write a professional timeline. Then you fix a colleague's bad timeline, and tell the story aloud.
- **Tomorrow:** 20 practice exercises.

## Our story: Approved (English, Chapter 18)

The next Thursday, it happened again. Not a USB this time. An email.

At 11:20, Amira from Marketing called the helpdesk, in tears. She'd received a strange email: *"New sign-in to your account from Amsterdam."* She wasn't in Amsterdam. She was in Liverpool, in a meeting about a product launch. And she remembered, now, that an hour earlier, she had clicked a link in a document-signing email and typed her password.

And then, during the meeting, her phone had buzzed with an MFA request. *Approve sign-in?* She'd been presenting slides. She thought it was her own laptop asking. She pressed **Approve**.

By 11:45, Marta, Kev and Bilal had stopped the attack. Password reset. All sessions closed. A strange inbox rule deleted. Now came the hard part: understanding exactly what had happened, and in what order.

Marta dropped a folder on Bilal's desk: a stack of printouts and his own notes from talking to Amira.

"Email gateway logs. Proxy logs. Microsoft sign-in logs. The file-sharing app's logs. And your interview notes," she said. "Write the timeline. Careful: one of these systems doesn't use UK time."

"Which one?"

"Find out," said Marta. "That's part of the job."

> **Big question for you:** Amira had MFA, the security tool everyone says will save us. But the attacker didn't break MFA. He just asked her to approve it, at a moment when she was busy and distracted, and she said yes. Can any security tool protect us if it depends on a human making the right decision, at the wrong moment? What would **you** design differently?

---

## How to work today

1. Do the five tasks **in order**. Task 2 is a puzzle: take your time.
2. Write in your English notebook, or in a document or spreadsheet.
3. Use a **different colour** to check.
4. Check Tasks 2, 3 and 4 with [Answers.md](Answers.md), section **Day 3: Workshop**.
5. Mark yourself honestly at the end.

---

## Task 1: Read the evidence (15 minutes)

Read all five pieces of evidence **twice**. Underline every **time**. Circle every **time zone** you see.

### Evidence A: Email gateway log (times in UTC)

```
2026-01-22 10:12:41 UTC  DELIVERED  from: sign@docu-sign-secure.net
  to: amira.hassan@northstar.example, leo.brooks@northstar.example,
      priya.shah@northstar.example
  subject: "Please review and sign: Q1 Marketing Contract"
  verdict: clean (link not yet known as malicious)
```

### Evidence B: Web proxy log (times in UTC)

```
2026-01-22 10:31:05 UTC  amira.hassan  GET   https://docu-sign-secure.net/view?id=88213
2026-01-22 10:33:47 UTC  amira.hassan  POST  https://login-micros0ft-verify.com/auth
```

### Evidence C: Microsoft 365 sign-in log (times in UTC)

```
2026-01-22 11:02:13 UTC  amira.hassan  Sign-in from 198.51.100.23 (Amsterdam, NL)
  MFA: push notification sent
2026-01-22 11:02:58 UTC  amira.hassan  MFA: APPROVED by user
2026-01-22 11:06:30 UTC  amira.hassan  New inbox rule created: "Move messages
  containing 'invoice' or 'payment' to folder RSS Feeds"
2026-01-22 11:34:10 UTC  admin.mnowak  Password reset; all sessions revoked
2026-01-22 11:41:52 UTC  admin.mnowak  Inbox rule deleted
```

### Evidence D: File-sharing app audit log (times in US Eastern Time, EST = UTC − 5 hours)

```
2026-01-22 06:15:22 EST  amira.hassan  Downloaded "Supplier_Contacts_2026.xlsx"
2026-01-22 06:16:04 EST  amira.hassan  Downloaded "Q1_Budget_Marketing.xlsx"
  source IP: 198.51.100.23
```

### Evidence E: Bilal's interview notes (talked to Amira at 11:50)

> *Amira, Marketing. Got email ~10:15 "sign contract", looked normal, from DocuSign she thought. Didn't open it straight away, was preparing slides for 11:00 launch meeting. Opened link ~10:30, page asked for Microsoft login, typed password, page showed error. Thought it was a bug. Went to meeting at 11:00. While she was presenting, phone buzzed — MFA request. Thought it was her laptop (she had just logged in to the meeting room screen). Approved. ~11:15 saw email "New sign-in from Amsterdam" on phone. After the meeting (~11:20) called helpdesk. Very upset.*

---

## Task 2: Sort the events (20 minutes)

1. **Convert** every time to **UTC**. (Evidence D is in EST: **add 5 hours**. In January, UK time = UTC, so Amira's times are also UTC.)
2. Make a list of **every event** in order of time. For each one, write: **time (UTC)**, **what happened** (in notes), **source** (A, B, C, D or E).
3. Where a time comes only from Amira's memory, write **approx.**
4. Look for **two** places where the logs give a more exact time than Amira's memory. Which time should you use?
5. Find the event that Amira **didn't know about** at all, and the event the attacker did **with** the files.

You should find about **12 to 14 events**.

---

## Task 3: Write the timeline (25 minutes)

Write the full timeline as a table, following **all** the rules from Day 2:

**Title:** *Timeline: INC-2026-0119, Phishing and account compromise, Amira Hassan (Marketing). All times UTC, 22 January 2026.*

| Time (UTC) | Event | Source |
|---|---|---|
| 10:12 | ... | Email gateway log |
| ... | ... | ... |

**Rules check:**
- [ ] One event per line; time first; 24-hour clock; all UTC.
- [ ] **Past simple** for events. **Past continuous** for background (at least **two**: *was preparing*, *was presenting*).
- [ ] **State verbs** in past simple (*thought, believed, wanted*).
- [ ] **approx.** for times from memory.
- [ ] Domains, file names and IPs written **exactly** as in the logs (use `code` format if you're typing).
- [ ] **Source** for every line.
- [ ] **No blame.** (No *careless, stupid, should have*.) Facts only.
- [ ] Full, short sentences.

**Then, under the table, write a 2-sentence summary** of the incident, as Priya would want it: the most important thing first.

---

## Task 4: Fix Leo's timeline (15 minutes)

Leo, a junior analyst from another team, wrote this timeline for a different incident. It has **ten** problems: tense mistakes, irregular verbs, missing information, guesses written as facts, unclear times, and blame. Find and fix them. Rewrite it as a correct table.

> **Timeline — website defacement**
>
> 3:10 — the attacker login to the CMS with the admin password
> 3:15 — he upload a php file called shell.php
> 3:20 — Then he was changing the homepage to a picture
> morning — the dev team find it when they arrive
> 9:05 — Dan restore the backup
> 9:30 — We find the admin password was "Admin123" because the stupid web team never changed it
> 9:45 — the attacker came from Russia

*Extra information you can use:* times come from the CMS log and are in UK time. 3:10 and 3:15 are a.m. Dan Walsh (Development) restored the backup. The dev team arrived at about 08:45 (according to Dan). The IP address was 203.0.113.88; a geolocation lookup says Russia, but IP locations can be wrong, and attackers often use VPNs.

---

## Task 5: Tell the story (15 minutes)

1. Using **only your timeline**, tell the story of Amira's incident **aloud**, as if you were explaining it to Priya in a two-minute meeting.
   - **Start with the summary** (the most important thing).
   - Then tell it **in order**, using time words: *At 10:12..., About twenty minutes later..., While she was presenting..., As soon as..., Meanwhile...*
   - Use at least **two** *when/while* sentences.
2. **Record it.** Aim for **90 seconds to 2 minutes**.
3. **Listen**, and check:
   - Past tenses all correct? Any *sended, payed, stealed*?
   - *-ed* sounds natural (*clicked* = *clikt*, not *click-ed*)?
   - Summary first?
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 4, Incident story, 2 minutes, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Order and time zones** | events out of order, or EST not converted | 1 or 2 events in the wrong place | all in order, all UTC |
| **Tenses** | many mistakes | 1 to 3 mistakes | all correct, incl. 2+ past continuous for background |
| **Timeline rules** | no sources, guesses as facts | some rules missing | all rules followed: approx., sources, exact names, no blame |
| **Leo's timeline** | fewer than 5 problems fixed | 5 to 8 fixed | 9 or 10 fixed |
| **Speaking** | did not record | recorded once | recorded twice, summary first, 2+ when/while |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Task 1: read the five pieces of evidence, underlined times, circled time zones.
- [ ] Task 2: converted EST to UTC and sorted all events.
- [ ] Task 3: wrote the full timeline table, checked the rules, and wrote a 2-sentence summary.
- [ ] Task 4: fixed Leo's timeline.
- [ ] Task 5: told the story aloud and recorded it twice.
- [ ] Marked myself and wrote my mark in PROGRESS.md.
- [ ] Added new mistakes to my "My mistakes" page.

## Skill tip

**Trust logs for times, people for reasons.** Logs are usually better than human memory for **when** something happened. But only people can tell you **why**: *I thought it was my laptop asking.* A great timeline uses both: exact times from logs, and the human story from interviews. Always say which is which.

## Study tip

**Practise time zones.** Security logs come from many systems, in many time zones: UTC, UK time, US time, the user's laptop time. Once this week, take three times from different time zones (for example, from a news article about an attack) and convert them to UTC. It's a small skill, but getting it wrong in a real investigation can send everyone in the wrong direction.

---

## Connections: how today links to everything else

- **Days 1 and 2:** the past simple, irregular verbs, the past continuous, *when/while*, and timeline rules: all used today.
- **Week 2:** *Is that right?* You checked facts by asking good questions in the interview.
- **Week 5:** after the timeline comes the **status update**: *We **have reset** the password. We **have deleted** the rule.* Present perfect.
- **Week 11:** the passive voice: *The email **was delivered** at 10:12. The rule **was created** at 11:06.* Another way to write timeline lines.
- **4301COMP / networking:** the IP address `198.51.100.23` is from a range used only for **documentation**. Real reports use real IPs; training materials use these safe ones.

## End of English, Chapter 18

It took Bilal an hour and a half. The hardest part was the file-sharing log. At first, he put the downloads at 06:15, before everything else, and the whole story made no sense: the attacker downloaded files **before** he stole the password? Then he saw the three letters: **EST**. He added five hours. 11:15. Of course. Nine minutes after the inbox rule.

When he finished, he wrote the summary at the bottom, then moved it to the top. Priya's rule.

> *An attacker stole Amira Hassan's password with a fake DocuSign email, and logged in to her account when she approved an MFA request by mistake during a meeting. In 32 minutes inside the account, he created a hidden inbox rule for invoice and payment emails, and downloaded two files, including our supplier contact list.*

Marta read the whole thing without a word. Then she read the summary again.

"*Invoice and payment emails*," she said slowly. "*Supplier contact list*." She looked at Bilal. "Does this remind you of anything?"

Bilal felt cold. "The invoice. Last year. The eighteen thousand pounds."

"Same playbook," said Marta. "He wanted to **be** Amira. To read her emails, hide the replies about payments, and contact our suppliers as Northstar." She picked up the phone. "We stopped him in time. But we need to tell every supplier on that list today. And Finance."

Before she dialled, she said one more thing.

"Bilal. You found the EST. And you saw the pattern from last year. That's not English. That's an analyst." She dialled. "The English is how we'll know you saw it."

---

## A word for you before you sleep

Today you did real analyst work: you took messy evidence from five sources, in two time zones, and turned it into one clear story that anyone can follow. The grammar (past simple, past continuous, *when* and *while*) was the tool. The result was understanding. In your career, you'll write many timelines, and some of them will matter a lot. Tomorrow: practice.

---

## Notes (hard words explained)

No new hard words in the lesson part. From the story and the evidence: ***playbook*** (a set of methods that someone uses again and again; also a document in a SOC that says what to do in each type of incident), ***revoke*** (to cancel officially: *revoke a session*), ***defacement*** (when an attacker changes a website's appearance, usually to show a message), ***CMS*** (Content Management System: software for editing a website, such as WordPress), ***geolocation*** (finding where in the world an IP address or device is).
