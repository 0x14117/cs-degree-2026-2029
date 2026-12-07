# English Week 4: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Some answers are your own writing: the examples here show **one** good way.

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** (a) clicked (b) deleted (c) tried (d) stopped (e) deployed (f) logged (g) copied (h) encrypted.

**2.** (a) /t/ (b) /ɪd/ (c) /d/ (d) /t/ (e) /ɪd/ (f) /d/.

**3.** (a) stole (b) sent (c) paid (d) found (e) took (f) bought (g) caught (h) said (i) thought (j) read (say *red*).

**4.** (a) *The attacker **sent** an email.* (b) *Did you **check** the logs?* (c) *The worm **spread** fast.* (*spread* doesn't change) (d) ***Was** the server offline?* (no *did* with *was*)

**5.** (a) *The attack started three hours **ago**.* (b) *I joined Northstar four weeks **ago**.*

**6.** *The user **didn't give** his password to the caller.* / ***Did** the user **give** his password to the caller?*

**7.** *An attacker **bought** a domain that **looked** like ours. He **sent** emails to our staff. Two people **clicked** the link. One person **typed** her password. The SOC **found** the problem the same day.*

---

## Day 2: Revision questions

**1.** (a) *I was reading the logs.* (b) *They were scanning the network.* (c) *The server wasn't responding.* (d) *Were you working from home?*

**2.** (a) *was eating* / *came* (b) *was blocking* / *was calling* (two long actions at the same time) (c) *was running*.

**3.** (a) *The user was typing his password **when** the screen froze.* / ***While** the user was typing his password, the screen froze.* (b) *I was writing the report **when** Marta called me.*

**4.** (a) First the alert came in; **then**, because of it, I checked the logs. (b) I was **already** checking the logs when the alert came in; the alert interrupted me.

**5.** (a) *Tom **thought** the file was a spreadsheet.* (state verb) (b) ***While** I **was checking** the logs, the server **crashed**.* (long + short: the roles were the wrong way round) (c) *The USB **contained** malware.*

**6.** (a) As soon as (b) At (c) until (d) Meanwhile (e) By.

**7.**

| Time | Event | Source |
|---|---|---|
| 14:10 | The user called the helpdesk and said his laptop was slow. | Helpdesk ticket |
| 14:25 | The helpdesk found an unknown program on the laptop. | Helpdesk notes |
| 14:30 | The SOC isolated the laptop. | EDR console |

---

## Day 3: Workshop

### Task 2: The events, sorted (all UTC)

The file-sharing log was in **EST**: 06:15 + 5 hours = **11:15 UTC**. The two places where the logs are more exact than Amira's memory: she said she opened the link at **~10:30** (the log says **10:31**), and she didn't know the exact time of the MFA approval (the log says **11:02**). **Use the log times**, and keep Amira's words for the **reasons**.

The event Amira didn't know about: the **inbox rule** (11:06). What the attacker did with files: **downloaded two files** (11:15 and 11:16).

### Task 3: Example timeline

**Timeline: INC-2026-0119, Phishing and account compromise, Amira Hassan (Marketing). All times UTC, 22 January 2026.**

| Time (UTC) | Event | Source |
|---|---|---|
| 10:12 | A phishing email ("Please review and sign: Q1 Marketing Contract") from `sign@docu-sign-secure.net` was delivered to Amira Hassan, Leo Brooks and Priya Shah. | Email gateway log |
| approx. 10:15 | Amira saw the email. She didn't open it at once, because she was preparing slides for an 11:00 meeting. | Interview with Amira |
| 10:31 | Amira opened the link in the email. | Web proxy log |
| 10:33 | Amira typed her Microsoft password on a fake login page (`login-micros0ft-verify.com`). The page showed an error. She thought it was a bug. | Web proxy log; interview |
| approx. 11:00 | Amira went to the product launch meeting. | Interview |
| 11:02 | The attacker signed in to Amira's account from `198.51.100.23` (Amsterdam). Microsoft sent an MFA request to Amira's phone. | Microsoft 365 sign-in log |
| 11:02 | While she was presenting, Amira approved the MFA request. She thought her own laptop was asking. | Sign-in log; interview |
| 11:06 | The attacker created a hidden inbox rule. It moved emails containing "invoice" or "payment" to the folder "RSS Feeds". | Microsoft 365 log |
| 11:15 | The attacker downloaded `Supplier_Contacts_2026.xlsx`. | File-sharing log (06:15 EST) |
| 11:16 | The attacker downloaded `Q1_Budget_Marketing.xlsx`. | File-sharing log (06:16 EST) |
| approx. 11:15 | Amira saw an email on her phone: "New sign-in from Amsterdam". | Interview |
| approx. 11:20 | After the meeting, Amira called the helpdesk. | Interview; helpdesk |
| 11:34 | Marta Nowak (SOC) reset Amira's password and closed all her sessions. | Microsoft 365 log |
| 11:41 | Marta deleted the inbox rule. | Microsoft 365 log |
| 11:50 | Bilal Khan (SOC) interviewed Amira. | SOC notes |

**Summary (example):** *An attacker stole Amira Hassan's password with a fake DocuSign email, and signed in to her account when she approved an MFA request by mistake during a meeting. In 32 minutes, he created a hidden inbox rule for invoice and payment emails and downloaded two files, including our supplier contact list.*

### Task 4: Leo's timeline, fixed

**Timeline: website defacement. All times UK time.**

| Time (UK) | Event | Source |
|---|---|---|
| 03:10 | The attacker logged in to the CMS with the admin password. | CMS log |
| 03:15 | The attacker uploaded a PHP file called `shell.php`. | CMS log |
| 03:20 | The attacker changed the homepage to an image. | CMS log |
| approx. 08:45 | The development team arrived and found the changed homepage. | Dan Walsh |
| 09:05 | Dan Walsh (Development) restored the website from a backup. | Dan Walsh / CMS log |
| 09:30 | We found that the admin password was the default password (`Admin123`). It was never changed. | SOC investigation |
| 09:45 | The attacker's IP address was `203.0.113.88`. A geolocation lookup suggests Russia, but this may not be accurate (attackers often use VPNs). | SOC investigation |

The ten problems: (1) 12-hour times with no a.m./p.m. → 24-hour clock; (2) *login* → *logged in*; (3) *upload* → *uploaded*; (4) *was changing* → *changed* (an event, not background); (5) *morning* → *approx. 08:45*; (6) *find* → *found*; (7) *Dan restore* → *Dan Walsh (Development) restored*; (8) *We find* → *found*; (9) *the stupid web team* → blame removed; (10) *came from Russia* → a guess written as a fact. Also: **no sources** on any line.

---

## Day 4: Practice exercises

### Section A: The past simple (regular)

**A1.** (a) blocked (b) updated (c) replied (d) logged (e) destroyed (f) permitted (g) encoded (h) queried (i) dropped (j) requested. (½ mark for 7 to 9.)

**A2.** (a) /t/ (b) /ɪd/ (c) /d/ (d) /t/ (e) /ɪd/ (f) /d/ (g) /t/ (h) /ɪd/. (½ mark for 5 to 7.)

**A3.** (a) *two hours ago* (b) *last week* (c) *on Monday* (d) *a year ago* (e) *last night*.

**A4.** (a) *The user didn't open the attachment. / Did the user open the attachment?* (b) *They didn't encrypt the database. / Did they encrypt the database?* (c) *Kev didn't block the IP range. / Did Kev block the IP range?*

**A5.** (a) were → *Were the servers offline?* (b) was → *Was the email from a fake domain?* (c) were → *Were there 300 failed logins?* (d) were → *Were Marta and Kev in the SOC?*

### Section B: Irregular verbs

**B6.** (a) stole, stolen (b) sent, sent (c) found, found (d) took, taken (e) broke, broken (f) wrote, written (g) knew, known (h) gave, given (i) forgot, forgotten (j) chose, chosen. (½ mark for 7 to 9.)

**B7.** (1) bought (2) looked (3) sent (4) said (5) were (6) clicked (7) gave (8) found (9) told (10) shut. (½ mark for 7 to 9.)

**B8.** (a) hid (b) spread (c) paid (d) said (e) caught (f) read. (½ mark for 4 or 5.)

**B9.** (a) *steal* (b) *find* (c) *send* (d) *know*.

**B10.** ***put, set, shut*** (and also ***cut***: any three of these four). *Read* changes its **sound**, so it doesn't count. Examples: *Someone **put** a USB stick in the laptop. I **set** a new password. We **shut** down the server.*

### Section C: The past continuous

**C11.** (a) was running (b) were eating (c) wasn't watching (d) were / doing.

**C12.** (a) was looking / found (b) was copying / sent (c) saw / isolated (d) was raining / was.

**C13.** (a) ***While** Amira was presenting her slides, her phone buzzed.* (or *Amira was presenting her slides **when** her phone buzzed.*) (b) *The server crashed **while** we were installing the update.* (c) *I was writing the timeline **when** Marta called me.* (d) *The user was typing her password **when** the page showed an error.*

**C14.** (a) *Tom **thought** the file was a spreadsheet.* (b) *The email **contained** a fake link.* (c) *Amira **believed** the email was from DocuSign.* (d) *We **needed** more information.*

**C15.** (a) In the first, I called Marta **because of** the alert, after it came in. In the second, I was **already** on the phone with Marta when the alert came in. (b) In the first, the plugging-in happened **at** 09:00. In the second, he was **in the middle of** plugging it in at 09:00 (it started just before).

### Section D: Timelines

**D16.** (a) As soon as (b) Meanwhile (c) until (d) By (e) Two minutes later (f) After.

**D17.** For example:
> *At 02:10, the attacker logged in with a stolen password. Five minutes later, at 02:15, he disabled the antivirus. Meanwhile, the night analyst was checking other alerts. At 02:35, the EDR detected ransomware, and at 02:40 the SOC isolated the server. By 09:00, the backup team had restored the files.*

(*had restored* is the past perfect: also correct: *the backup team restored the files by 09:00*.)

**D18.**

| Time | Event | Source |
|---|---|---|
| 16:05 | Ravi (IT) called the helpdesk. He said he couldn't log in to the server. | Helpdesk ticket |
| 16:12 | The SOC checked the logs and saw 50 failed logins from `203.0.113.9` since 15:50. | SIEM |
| 16:15 | Kev blocked the IP address. | Firewall log |
| 16:20 | Ravi logged in successfully. | Ravi, by phone |
| 16:30 | Kev wrote a ticket. | SOC notes |

**D19.** For example (all times UK time):

| Time | Event | Source |
|---|---|---|
| 14:00 | The user received a phishing email. | Email log |
| 14:10 | The user clicked the link in the email. | Proxy log (or interview) |
| 14:12 | She entered her password on the fake page. | Proxy log |
| 14:40 | The attacker logged in to her account. | Sign-in log |
| 14:50 | The attacker sent emails to 30 of her contacts. | Mail log |
| 15:00 | The attacker's IP address appears to be in China (geolocation; may not be accurate). | IP lookup |

Problems: 12-hour clock; *receive*; *clicked it* (what?); blame (*because she is not careful*); no source on 14:10; *was enter*; *later* (the log says 14:40); *logs in*; *sended*; *is from China* (a guess as a fact, no source). 1 mark for 8 or more fixed; ½ for 5 to 7.

**D20.** For example:
> *This morning, someone created an unauthorised admin account on our domain controller, but we disabled it within seven minutes of the alert. Jess Parry arrived at the office at 08:55. At 09:03, the SIEM alerted on a new admin account, `svc_backup2`. When Jess checked the account, she found that nobody in IT had created it. She disabled the account at 09:10, and escalated to Marta Nowak two minutes later. Marta found that the account was created at 03:17 from the server `WEB-02`. At 10:15, IT took `WEB-02` offline for investigation.*

1 mark: summary first, correct order, *when/while*, three irregular verbs (*found, took, was/were...*), no blame.

---

## Day 5: Quiz answers

### Part A (8 marks)

1. **(c)** 2. **(b)** 3. **(b)** 4. **(a)** (*clikt*) 5. **(b)** 6. **(b)** 7. **(b)** 8. **(c)**

### Part B (10 marks)

**9.** (a) stole (b) spread (c) caught (d) tried.

**10.** (a) *spread* (b) *didn't **see*** (c) *There **were** 400...* (d) ***last** week* (no *the*).

**11.** (a) *I was reading the logs **when** the alert came in.* (or ***While** I was reading the logs, the alert came in.*) (b) ***While** the attacker was copying files, the EDR blocked him.* (or *The attacker was copying files **when** the EDR blocked him.*)

**12.** (a) *The user **didn't give** his password to the caller.* (b) ***Did** the user **give** his password to the caller?*

**13.**

| Time | Event | Source |
|---|---|---|
| 15:20 | The EDR blocked malware on FIN-LT-007. | EDR log |
| 15:25 | Jess isolated the laptop. | EDR console |

### Part C (6 marks)

**14.** Example answer:
> *Today, a phishing email reached seven people in Marketing, but the EDR blocked the only attack, and nobody else opened the attachment. At 13:02, Leo Brooks received an email with a fake invoice. While he was eating lunch at his desk, he opened the attachment, at 13:20. The EDR immediately blocked a macro in the file and sent an alert. Kev Doyle isolated Leo's laptop four minutes later. Then Kev found the same email in six other mailboxes and deleted it. By 14:10, he confirmed that no other user opened the attachment.*

Common mistakes:
- starting with *At 13:02...* (Priya needs the **summary** first);
- *Leo was opening the attachment* (an event: past simple);
- *Kev finded* / *Kev sended* (irregular verbs: *found, sent*);
- adding blame (*Leo should know better*).
