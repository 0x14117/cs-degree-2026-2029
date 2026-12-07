# English Week 22: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. For writing tasks, the examples show **one** good way. Your answer is right if the grammar is correct, the certainty matches the evidence, and it's **blameless**: roles, not names; conditions, not faults.

> The Leeds incident, Northstar Systems, Harbourline Facilities and all the IP addresses (from the ranges reserved for documentation) are **fictional**, created for this course.

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** (a) *Owen said that he was pulling the cable out at that point.* (b) *Kev said that he had disabled the VPN account.* (c) *Priya said that they wouldn't pay.* (d) *Fraser said that the backups could be restored by Sunday.*

**2.** *She said that the backups **are** stored offline.* (choose this when it's **still true** and that matters to the reader) / *She said that the backups **were** stored offline.* (normal backshift; fine in a narrative, but a reader might wonder whether it's still true).

**3.** (a) *I asked when she had first noticed the file names.* (b) *I asked whether anyone else had had the password.* (c) *Kev asked why the alert hadn't fired earlier.*

**4.** (a) *She suggested restarting it.* / *She suggested that I (should) restart it.* (b) *He told me to wait.* / *He said that I should wait.* (c) *I asked him where the server was.* (d) *She said that she had clicked the link.* / *She told me that she had clicked the link.*

**5.** (a) *The engineer said that the password had been on a card in the van.* (b) *Diane said that she hadn't downloaded anything.*

**6.** Examples. **Open:** *Can you tell me what happened when the pop-up appeared?* **Specific:** *What time was that, roughly?* **Checking:** *So, just to check: it appeared after you opened the attachment, and you closed it straight away?* **Leading (don't ask):** *You clicked on it, didn't you?*

**7.** Because it was **his** analysis, not what she said. Keeping it separate keeps the statement accurate, protects the witness from his assumptions, and lets anyone reading it later see clearly what she said and what he concluded (and his conclusion could change with new evidence).

---

## Day 2: Revision questions

**1.** (a) *If the backups **hadn't been** tested, the restore **would have taken** much longer.* (b) *We **wouldn't have lost** Friday's work if the backup **had run** at lunchtime too.* (c) *If Diane **hadn't called** the help desk, the encryption **might have spread** to more shares.*

**2.** (a) *If we **had known**, ...* (no *would* in the *if* clause) (b) *...we **would have caught** it.* (c) *Diane's click **can't have** caused it.* (d) *We **should have** tested it.*

**3.** (a) *If the exception had expired, we wouldn't be writing this review now.* (b) *If Harbourline weren't such a small company, it would have set up individual accounts.*

**4.** (a) ***must have***: the first attempt succeeded, which is strong evidence. (b) ***may have***: the traffic is real, but its content is unknown. (c) ***can't have***: the evidence rules it out.

**5.** ***Had** the alert rule included supplier accounts, the login would have been flagged.*

**6.** The feeling, **after** something has happened, that the outcome was obvious or predictable all along. It's dangerous because it makes people blame others (and themselves) for not seeing something that wasn't visible at the time, and it hides the real causes in the system.

**7.** (a) *The alert rule excluded supplier accounts, a change made in July to reduce daily false alerts.* (b) Replace with the **specific** weakness: *The process relied on one person remembering a date that was recorded only in a ticket.* (c) *The exception was not switched off, because the exception process had no end-date field and no reminder.*

---

## Day 3: Workshop

### Task 1: problems in the blaming draft

Any ten: (1) *Ravi* (a name); (2) *stupidly* (judgement); (3) *forgot about it* (blames memory, not process); (4) *Kev* (a name); (5) *turned off the alert* (inaccurate: an **exclusion** was added; the alert wasn't turned off); (6) *Obviously* (hindsight bias); (7) *should never have been given* (hindsight; ignores why it made sense); (8) *must have stolen* (wrong certainty: the evidence supports *may have copied*); (9) *all the Finance data* (no evidence for *all*); (10) *Diane* (a name) and *which didn't help* (implies a connection that the evidence rules out); (11) *Luckily*; (12) *Owen heroically* (a name; hero language); (13) *saved the day* (dramatic, imprecise); (14) *human error* (vague; not a root cause); (15) *Everyone involved should have known better* (blame; hindsight); also: no times, no impact numbers, no status.

**Model summary (99 words):**
> *On Friday 16 October, ransomware encrypted the file shares on the Leeds file server. The attacker had logged in through the VPN at 02:14 on Thursday 15 October, using a shared supplier account that had a temporary exception from MFA. The server was disconnected eight minutes after the first alert, and files were restored from Thursday night's backup by Sunday evening. No ransom was paid. About 40 staff lost one working day of changes. About 2.1 GB of data may have been copied; its content is not yet known. The incident was reported to the ICO as a precaution.*

### Task 2: model statements

**(a)** *The on-site engineer said that he had been in the server room when a SOC analyst rang and told him to isolate LDS-FS-01 immediately. He explained that he had first tried the remote shutdown on the switch, but that it had been taking about two minutes and the number of changed files had still been rising, so he had disconnected the network cable by hand at about 15:15. He said that he would do the same again.*

**(b)** *The Harbourline engineer said that the company's three engineers shared one work phone, and that in July they had asked for more time to set up separate accounts. He explained that they had planned to do this in August but had been short-staffed. He said that the password had been written on a card in the company van, and that one engineer's email account had been compromised in September. He said that they believed the password had been in an email in that account. He said, "We're really sorry."*

**(c)** *The SOC analyst said that in July the Harbourline account had triggered the unusual-location alert almost every day, sometimes twice, because of logins from Manchester and Leeds. He explained that he had excluded supplier accounts from the alert to reduce the false alerts, and that he had not set an end date for the exclusion.*

**Discussion:** the apology is part of what was said, so it can be quoted accurately. But a blameless review doesn't need an apology to be **in** it, and shouldn't make anyone feel they must apologise. Many reviews leave apologies in the statement, and out of the summary.

### Task 3: model contributing factors (short versions)

1. *The 30-day MFA exception was not switched off, because the exception process had no end-date field and no reminder. The exception itself was reasonable: it gave the supplier time to set up individual accounts. **Had** the process included an end date, MFA would have been re-enabled on 8 August.*
2. *The supplier's three engineers shared one account and one MFA device. For a small supplier, this was practical, but it made individual MFA impossible and meant the password was written down and emailed.*
3. *The unusual-location alert excluded supplier accounts. The exclusion was added in July to stop daily false alerts. If the alert rule had included supplier accounts, the 02:14 login would almost certainly have been flagged.*
4. *The shared account had access to all Leeds shares, not only the Facilities share it needed. If its access had been limited, the encryption would not have reached the Finance and Projects shares, and we would not now be investigating a possible copy of Finance data.* (mixed)
5. *The password **may have** been exposed through the supplier's compromised email account in September. The attacker **must have** known the password before 02:14 on 15 October, because the first login attempt succeeded.*

**What went well:** *If the backups hadn't been restore-tested in September, the restore might have failed or taken much longer.* / *Had the on-site engineer waited for the remote shutdown, more files would have been encrypted.* / *If the Leeds office manager hadn't rung the help desk within minutes, we would have lost more time.*

**Still unknown:** *It is not yet known what the 2.1 GB of outbound data contained.* / *The attacker may have used other credentials that we have not yet found; the investigation is continuing.*

### Task 4: a model post-incident review (about 680 words, not counting the timeline)

> **Post-incident review: ransomware on the Leeds file server, 15–18 October 2026**
> **Status:** final draft. **Author:** SOC analyst. Names have been deliberately omitted; roles are used instead. The full incident log, with names, is held by the Head of Security.
>
> **1. Summary**
> On Friday 16 October, ransomware encrypted the file shares on the Leeds file server. The attacker had logged in through the VPN at 02:14 on Thursday 15 October, using a shared supplier account that had a temporary exception from MFA. The server was disconnected eight minutes after the first alert, and files were restored from Thursday night's backup by Sunday evening. No ransom was paid. About 40 staff lost one working day of changes. About 2.1 GB of data may have been copied; its content is not yet known. The incident was reported to the ICO as a precaution.
>
> **2. Impact**
> About 40 Leeds staff had no access to shared files from 15:00 on Friday until 09:00 on Monday. Changes made on Friday 16 October were lost. About 2.1 GB was sent from the server to an unknown address on Thursday morning; it may have included files from the Finance and Projects shares. There is no evidence of access to Liverpool systems. No ransom was paid.
>
> **3. Timeline (BST)**
>
> | Time | Event |
> |---|---|
> | Thu 15 Oct, 02:14 | VPN login, shared supplier account, unknown IP; no MFA; no alert |
> | Thu 15 Oct, 03:40–04:10 | About 2.1 GB sent from the server to an unknown IP |
> | Thu 15 Oct, 23:00 | Nightly backup completed |
> | Fri 16 Oct, ~14:58 | Encryption began on Leeds shares |
> | Fri 16 Oct, 15:03 | Leeds office manager reported renamed files to the help desk |
> | Fri 16 Oct, 15:11 | SIEM alert: mass file changes |
> | Fri 16 Oct, 15:19 | Server physically disconnected |
> | Fri 16 Oct, 15:22 | Supplier account disabled |
> | Sun 18 Oct, 21:00 | Restore completed |
> | Mon 19 Oct, 13:30 | Reported to the ICO as a precaution |
>
> **4. What went well**
> The Leeds office manager reported the problem within minutes, and the help desk gave the right instruction immediately. The on-site engineer disconnected the server by hand when remote isolation was too slow; had he waited, more files would have been encrypted. The backups had been restore-tested in September, so the restore worked first time. The no-payment policy was clear, and no time was lost debating it.
>
> **5. Contributing factors**
> *The MFA exception did not expire.* In July, a 30-day exception was approved so that the supplier could set up individual accounts. This was a reasonable decision. However, the exception process had no end-date field and no reminder, so the end date existed only in a ticket. Had the process included an end date, MFA would have been re-enabled on 8 August.
> *The account was shared.* The supplier's three engineers shared one account and one MFA device, which was practical for a small company but made individual MFA impossible. The password was written down and emailed, and it may have been exposed when an engineer's email account was compromised in September.
> *The login did not generate an alert.* Supplier accounts had been excluded from the unusual-location alert in July, to stop daily false alerts caused by the shared account. The exclusion was reasonable at the time, but it had no end date or owner. If the rule had included supplier accounts, the 02:14 login would almost certainly have been flagged.
> *The account had more access than it needed.* It could reach all Leeds shares. If its access had been limited to the Facilities share, we would not now be investigating a possible copy of Finance data.
>
> **6. What we don't know yet**
> It is not yet known what the 2.1 GB contained, or whether the attacker used any other credentials. The investigation is continuing with an external forensics provider.
>
> **7. Actions**
>
> | Action | Owner | Due |
> |---|---|---|
> | Add a mandatory end-date field, reminder and automatic expiry to the exception process; review all open exceptions | Infrastructure manager | 30 Oct |
> | Give every alert exclusion an owner, reason and end date; review monthly | SOC lead | 30 Oct |
> | Replace shared supplier accounts with individual accounts with MFA | Supplier relationship manager | 13 Nov |
> | Limit supplier accounts to the shares they need; review quarterly | Infrastructure manager | 13 Nov |
> | Complete the forensic analysis of the 2.1 GB and update the ICO | Head of Security | 27 Nov |
> | Add "exceptions and exclusions" to the quarterly security report to the board | Head of Security | Q4 report |
>
> **8. Lessons**
> Two reasonable, temporary decisions became permanent because nothing made them end. The lesson is not that people should remember better, but that every exception, exclusion and temporary access must carry an end date and an owner. If it has no end date, it is not temporary.

### Task 5: a model answer to "whose fault?" (about 30 seconds)

> *Honestly, it wasn't one person's fault. Two sensible decisions in July, an MFA exception for a supplier and an alert exclusion to stop false alarms, were both meant to be temporary, and our process had no way to make them end. The attacker found the gap. We've now added end dates, reminders and owners to both, and we've reviewed every open exception: there were nineteen.*

---

## Day 4: Practice exercises

### Section A: Reported speech

**A1.** (a) *Owen said (that) the server was still encrypting.* (b) *Kev said (that) he had disabled the account.* (c) *Fraser said (that) the restore would finish on Sunday.* (d) *Diane said (that) she couldn't open any files.* (e) *The engineer said (that) they might need a new password policy.*

**A2.** *The help desk analyst said that he had taken the call on the afternoon of Friday 16 October, in the office, that he was writing up the ticket that day (Saturday 17 October), and that he would send it on Sunday 18 October.* (Accept *there* for *here*, and *the previous day / that day / the following day* if dates are also clear.)

**A3.** (a) *I asked when the encryption had started.* (b) *I asked whether the account was / had been shared.* (c) *I asked who else had had the password.* (d) *Priya asked why the alert hadn't fired.* (e) *I asked whether they had restored the Finance share yet.*

**A4.** (a) *Kev told Owen to isolate the server.* (b) *Priya suggested restoring from Thursday's backup.* / *...suggested that we restore...* (c) *The help desk told her not to open any more files.* (d) *Marta reminded me to log the times.* (e) *I advised him to change his password.*

**A5.** (a) *The Harbourline engineer said that the password had been on a card in the van.* (b) *Diane said that nothing had appeared to happen when she clicked the link.* (c) *The analyst said that he had not put an end date on the exclusion.*

### Section B: Third and mixed conditionals

**B6.** (a) *had had*; *couldn't have logged* (b) *hadn't rung*; *would have been* (c) *would have lost*; *hadn't run*

**B7.** (a) *had had*; *would have been* (b) *wouldn't have reached*; *had only had* (c) *had waited*; *might have spread*

**B8.** (a) *If we **had tested** the alert, ...* (b) *...we **would have had** to rebuild...* (c) *...the password **wouldn't have been** shared.* (d) *If we **had known**...*

**B9.** (a) *If the exception had expired in August, we wouldn't be writing a post-incident review now.* (b) *If Harbourline weren't such a small company, it would have set up individual accounts in July.* (c) *If the backups hadn't been tested in September, Leeds might not be working normally today.*

**B10.** (a) *Had the alert rule included supplier accounts, the login would have been flagged.* (b) *Had the backups not been tested, the restore might have failed.* (c) *Had we known about the supplier's compromised email, we would have reset the password immediately.*

### Section C: Modal perfects

**C11.** (a) *must have* (b) *may have* (c) *can't have* (d) *must have* (the account was used at 02:14 on Thursday, so the attacker had the password by then)
(e) **None of the three is quite right.** *Can't have* is too strong: *no sign* means we haven't **found** evidence, not that it's **impossible**. *May have* suggests that we suspect it. The accurate version is: *The Liverpool systems **do not appear to have been** affected: there is no sign of any access from the VPN session.* (Give yourself the mark if you chose *can't have* **and** noticed the problem, or if you wrote a more accurate phrase.)

**C12.** (a) *didn't need to pay*: payment wasn't necessary, and we didn't pay. (b) *needn't have stayed*: I **did** stay, but it turned out not to be necessary.

**C13.** (a) *The attacker must have used an automated tool.* (b) *The attacker may have been part of a known group.* (Weak evidence: many groups use that address.) (c) *The attacker must have tried to hide their activity.* (or *is very likely to have tried*: strong evidence.)

**C14.** (a) *should have*: **B** (a named person) (b) *should have*: **BL** (a process) (c) *would have*: **BL** (the imagined result) (d) *could have*: **BL** (a possible action, with the reason it wasn't used)

**C15.** (a) **H** (b) **F** (c) **H** (d) **F**. Example explanation: (a) uses *obvious*: it wasn't obvious before the attack; the account had been used safely for years.

### Section D: Blameless language and full tasks

**D16.** (a) *The alert rule excluded supplier accounts, a change made in July to reduce false alerts.* (b) *The process relied on one person remembering a date that was recorded only in a ticket.* (or another specific weakness) (c) *Three Harbourline engineers shared one account and one MFA device, which made individual MFA difficult.* (d) *The account's permissions were not reviewed, because no process required supplier access to be reviewed.*

**D17.** Examples:
(a) *At the time, this was reasonable because the supplier needed time to set up individual accounts, and blocking their access completely would have stopped building maintenance in Leeds.*
(b) *At the time, this was reasonable because the remote shutdown was taking about two minutes and the number of encrypted files was still rising.*
(c) *At the time, this was reasonable because the school computers are wiped every week and she had no computer at home.*

**D18.** Examples:
(a) *Action: add a mandatory end-date field and automatic expiry to the exception process. Owner: infrastructure manager. Due: 30 October.*
(b) *Action: give every alert exclusion an owner, a reason and an end date, and review them monthly. Owner: SOC lead. Due: 30 October.*
(c) *Action: require individual accounts with MFA for all supplier staff, and remove shared accounts. Owner: supplier relationship manager. Due: 13 November.*

**D19.** Model (about 160 words with the heading):
> **Witness statement: Help desk analyst**
> **Taken by:** Bilal Khan, SOC Analyst, in person, Tuesday 20 October 2026, 10:00
>
> *The help desk analyst said that just after 15:00 on Friday 16 October, the Leeds office manager had rung the help desk. He said that she had seemed calm. He said that she had told him: "All my files have got a weird ending, .lck, and they won't open."*
>
> *He said that he had asked her whether anyone else in the office had the same problem, and that she had said she would ask. He said that he had then told her to unplug the network cable from her laptop straight away and not to open anything else.*
>
> *He said that he had logged a ticket at 15:05 and had rung the SOC, and that he thought a SOC analyst had answered. He added that the office manager had asked him whether she had done something wrong, and that he had told her that he didn't know yet.*

**Check:** heading; neutral verbs (*said, told, asked, added*); backshift; the instruction reported with *told her to... not to...*; the reported question with *whether* and statement word order; one direct quotation (the exact words about the files); no analysis; roles (*the Leeds office manager*, *a SOC analyst*) rather than names for other people.

**D20.** Model (about 200 words):
> **Contributing factors**
> *The access key was committed during an urgent fix.* The change was made late at night to restore a service for a customer, and the configuration file was committed by accident. Under that time pressure, the mistake was easy to make and hard to notice.
> *The repository was public.* It had been made public in October so that an external contractor could see the code. This was meant to be temporary, but it had no end date. Had the repository been private, the key would not have been visible on the internet.
> *There was no secret scanning.* No automatic check looked for keys or passwords in commits. If scanning had been in place, the commit would probably have been blocked or flagged within minutes.
> *The key had more access than it needed.* It could reach every storage bucket, not just the one the application used. If its access had been limited, we would not now be checking every bucket for possible downloads.
> The key must have been seen by someone outside the company, because it was used from an unknown IP address 40 minutes after publication. Files may have been downloaded; it is not yet known whether they were.

**Check:** no names; *why it made sense*; one inversion (*Had...*) and one third conditional; one mixed conditional (*we would not now be checking*); *must have* with strong evidence; *may have* for the unknown.

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1** c **2** a **3** d **4** b **5** a **6** c **7** d **8** b

**Reasons:** (1) *have done → had done*. (2) Statement word order, no *did*, no question mark. (3) *told + person + to*. (4) *said* is neutral; the others judge. (5) *if* + past perfect, *would have* + pp. (6) The evidence rules it out → *can't have*. (7) *Had* + subject + pp. (8) A role-free, neutral description with the reason.

### Part B (2 marks each)

**9.** (1 each) (a) *Priya said (on Friday 16 October) that they wouldn't pay the ransom.* (b) *Fraser said that the restore would be finished by the evening of Saturday 17 October.*

**10.** (½ each) (a) *If we **had known**, ...* (b) *The attacker **can't have** used Diane's laptop.* (c) *We **should have** tested...* (d) *Kev **told** Owen to isolate the server.*

**11.** (1 each) (a) *If the backups hadn't been restore-tested in September, Leeds might not be working normally now.* (b) *If the exception had expired, we wouldn't be writing a post-incident review now.*

**12.** (1 each) (a) *The attacker must have used an automated tool.* (b) *Finance files may have been copied.*

**13.** (1 each) (a) *MFA was not switched back on, because the exception process had no end date or reminder.* (b) *Three Harbourline engineers shared one account, which made individual MFA difficult.*

### Part C (6 marks)

**14.** Model (149 words):
> *Three factors contributed to the loss of unencrypted data. First, the laptop had been excluded from the encryption project, which covered only laptops less than three years old. At the time, this was reasonable: older laptops were due to be replaced, and encrypting them would have used time the project needed elsewhere. Second, the replacement was delayed by a supplier shortage, but the exclusion was not reviewed when the date passed. Had the exclusion been linked to the replacement date, the laptop would have been encrypted in September. Third, a spreadsheet of customer contact details was stored locally rather than on the shared drive, which was the quickest option for sales calls away from the office. There is no evidence yet that the data has been accessed, but it may have been. What went well: the theft was reported within an hour, so the laptop's accounts were disabled quickly.*

**Check against the marking points:**
1. **Blameless:** no names, no *careless*, no *human error*; *a member of staff*.
2. **Factors:** the exclusion; the delay without review; local storage.
3. ***Why it made sense:*** *older laptops were due to be replaced...*; *the quickest option for sales calls*.
4. **Inversion:** *Had the exclusion been linked...*
5. **Modal matching evidence:** *it may have been* (no evidence yet either way).
6. **What went well**, formal register, 120–160 words.

---

*End of Week 22 answers. Next week: sounding natural: phrasal verbs, collocations, tone, and the final polish.*
