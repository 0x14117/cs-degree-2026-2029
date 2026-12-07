# English Week 21: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Many answers this week are about **you**: the examples show **one** good way. Your answer is right if it's **true**, **specific**, has **you** clearly in the action, and has a **result**.

> Northstar Systems, Merseyway Health Partnership and their adverts are **fictional**, created for this course.

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** Every line in the advert tells you what the employer will look for, in your CV, your letter and your interview. For each **essential** item, find **evidence** (a specific example with a result), and make sure it appears in your CV **and** your cover letter.

**2.** Any five: photograph; date of birth or age; marital status; religion; father's name; national ID number (CNIC) or passport number; height, weight, health; an *Objective* statement. **ID number:** it's personal data that could help someone steal your identity, and you're sending your CV to strangers. A security candidate who leaks their own data makes a poor first impression.

**3.** It's generic (anyone could write it), about what **you** want, not what you **offer**, and uses old-fashioned words (*reputed, utilise, mutual growth*). Example: *Second-year Cyber Security student with experience triaging phishing alerts in a part-time SOC role and building a home lab with a SIEM. Looking for a placement where I can develop my investigation and reporting skills.*

**4.** Examples: (a) *Resolved around 25 password reset requests a week; wrote a self-service guide that reduced requests by 30%.* (b) *Redesigned the contact page of the company website, reducing load time from 6 to 2 seconds.* (c) *Supported up to 40 students a day in a college computer lab, resolving login and printing problems.*

**5.** (a) *I have two years' experience in IT support.* (b) *Please find attached my CV.* / *I've attached my CV.* (c) *I have studied here since 2025.* / *I've been studying here since 2025.* (d) *I look forward to hearing from you.*

**6.** Example: *I'm writing to apply for the Junior SOC Analyst role advertised on LinkedIn. I'd like to join your team because your work protecting schools and colleges matches what first made me interested in security: helping people who aren't technical stay safe.*

**7.** Any three, with reasons: screenshots of internal systems or tools (they show attackers what you use); IP addresses, server names or network details; details of incidents or vulnerabilities (*fixed a critical bug in our portal today*: tells attackers where to look); colleagues' names and roles (useful for targeted phishing); your work email address publicly (invites phishing).

---

## Day 2: Revision questions

**1.** *Can you do the job? Will you do it well? Will you fit here?*

**2.** Check: starts with the **present** (who you are now), 1 or 2 **relevant** past highlights, a **future** that connects to the role. 60 to 90 seconds.

**3.** **S**ituation, **T**ask, **A**ction, **R**esult. The **Action** should be the longest, because it shows what **you** actually did: the skills the interviewer is assessing.

**4.** *I found the infected machine. The team isolated it, and I wrote half of the report with a colleague.* (Or: *My part was finding the infected machine and co-writing the report; the team handled the isolation.*)

**5.** Everyone says it; interviewers don't believe it; it isn't really a weakness; it says nothing about improvement. Better: a **real** weakness that isn't essential to the job, and what you're doing about it (see Day 2, Part 4, the example).

**6.** Example: *First, I'd ask them which site, and when they entered the password. If it was recent, I'd reset their password straight away, and check that MFA is still in place. Then I'd look at the sign-in logs for anything unusual since then, and check their mailbox for new forwarding rules. If I saw signs that someone else had logged in, I'd escalate it as an incident. And I'd thank them for telling us quickly.*

**7.** Example: *I haven't used QRadar myself. I've used Microsoft Sentinel at university and written basic queries to search sign-in logs, so I understand how a SIEM works. I'd expect the concepts to transfer, and I'd start with the vendor's training and the team's existing searches.*

---

## Day 3: Workshop

### Task 2: a model *Tell me about yourself* (for Merseyway, about 70 seconds)

> *I'm a second-year Cyber Security student at LJMU, and I work part-time as a junior analyst in a security operations centre, mostly triaging phishing and endpoint alerts. Before university, I ran a college computer lab in Pakistan, which is where I saw how easily people can be tricked, and why security has to work for people who aren't technical. Recently, I wrote part of a security report for a company board, and gave a phishing talk to eighty staff. What I'm looking for now is a placement where security directly protects people, and that's why healthcare, and Merseyway, really interests me.*

### Task 3: what to check

Use the table in the task. The most common problems: a situation longer than the action; *we* throughout; no number in the result; a story that stops without a result; going over two minutes.

### Task 4: a model scenario answer (the nurse)

> *Can I just check: is it her work email, and do we have MFA on it? ... OK. First, I'd reassure her and thank her for calling quickly. Then I'd disable her account or reset her password and revoke her active sessions straight away, so the attacker loses access. At the same time, I'd check her mailbox for new forwarding or deletion rules, because attackers often hide their messages that way, and remove them. Then I'd look at what was sent from her account, to whom, so we can warn those people. If I saw signs of wider access, such as other accounts or patient systems, I'd escalate to the on-call manager immediately. Throughout, I'd write down the times and what I'd checked, for the incident report.*

**Technical: model answers**
1. *A vulnerability is a weakness, for example a bug or a misconfiguration. An exploit is the method or code that takes advantage of it.*
2. *To keep access to information without logging in again, and to hide their activity: for example, forwarding all emails to an outside address, or moving replies into a folder the user never checks.*
3. An honest answer is best: *I'm not completely sure. I know EDR is software on endpoints that detects and responds to threats. As I understand it, XDR combines data from more sources, like email and network, but vendors use the term differently, so I'd want to look at a specific product before comparing them.*
4. *Sign-in logs from the identity provider (for example Entra ID), including location, device and MFA result; then VPN and firewall logs; then endpoint logs for that user's device; and mailbox audit logs if it's an email account.*
5. *DMARC is an email standard that lets a domain owner tell receiving servers what to do with emails that fail checks (SPF and DKIM) and claim to come from their domain: for example, quarantine or reject them. It helps stop attackers sending emails that pretend to be from that domain.*

### Task 5: a model explanation (ransomware, for HR)

> *Ransomware is harmful software that locks an organisation's files and systems, and then the criminals demand money to unlock them. It's a bit like someone breaking into a clinic at night, changing all the locks on the filing cabinets, and leaving a note asking for money for the keys. The difference is that it can happen to every cabinet in every clinic at the same time, in minutes. For a health organisation, that means appointments, records and test results might be unavailable, so patients could be affected directly. That's why backups that are kept separately, and fast detection, matter so much. Does that make sense, or would an example help?*

**Model thank-you email (about 60 words, not counting the subject line):**
> *Subject: Thank you: Graduate Cyber Security Analyst interview*
>
> *Dear Ms Adeyemi,*
>
> *Thank you for the opportunity to interview for the Graduate Cyber Security Analyst role today. I particularly enjoyed our discussion about protecting clinic systems, and it confirmed how much I'd like to contribute to your team.*
>
> *Please pass on my thanks to the rest of the panel. I look forward to hearing from you.*
>
> *Kind regards,*
> *Bilal Khan*

---

## Day 4: Practice exercises

### Section A: CVs

**A1.** Leave out: **(a)** photograph, **(c)** date of birth, **(e)** father's name, **(f)** marital status, **(h)** ID number, **(j)** religion, **(k)** *Objective*. Keep: (b), (d), (g), (i).

**A2.** (a) D (b) A (c) D (d) A (e) D (f) A

**A3.** (a) *I have three years' experience in IT support.* (b) *Monitored alerts...* (an action verb) / *Responsible for monitoring alerts.* (correct, but weak) (c) *I have worked at Northstar since January 2026.* (d) *Good command of Python and Linux.* / better: *Python and Linux (used daily in a home lab).* (e) These are **clichés**: everyone writes them, and they can't be proved. **Show** them instead with achievements and projects.

**A4.** Model (51 words):
> *Final-year BSc Computer Science student at the University of Buner, with a home lab running a firewall and a SIEM, and a year of volunteer IT support at a local school. Interested in detection and incident response. Looking for a graduate SOC analyst role where I can develop my investigation skills.*

**A5.** Examples:
(a) *Applied monthly security updates to 120 laptops, keeping 95% patched within 7 days.*
(b) *Triaged around 30 reported phishing emails a week, blocking 12 malicious domains.*
(c) *Supported up to 40 students a day in a college computer lab, resolving login and printing problems.*

### Section B: Cover letters

**B6.** (a) *Yours sincerely,* (b) *Yours faithfully,* (c) *Kind regards,* (or *Best regards,*)

**B7.** (a) *Please find attached my CV.* / *I've attached my CV.* (b) *Please let me know if you need anything else.* (or say exactly what you need) (c) *Thank you for considering my application.* (d) *I look forward to hearing from you.* (e) *Dear Mr / Ms [surname],* or *Dear Hiring Manager,*

**B8.** **c, d, e, a, b**

**B9.** Model (76 words):
> *You're looking for someone who can communicate clearly with non-technical staff. As a volunteer IT supporter at a school, I noticed that teachers kept clicking fake "password expiry" emails. I made a one-page guide with screenshots and gave a ten-minute talk at a staff meeting. In the following term, teachers reported 14 suspicious emails, compared with none before, and no accounts were compromised. I'd bring the same practical approach to supporting your clinical and office staff.*

**B10.** (a) **A**: *I believe I'd be a strong fit for this role because...* (b) **H**: *Although I'm early in my career, I've already...* (and then evidence) (c) **A**: *I'm confident I could make a real contribution to your team.* (d) **H**: *As a student, I bring recent training and practical experience from...*

### Section C: Interviews

**C11.** (a) **3** (b) **1** (c) **5** (d) **2** (e) **4**

**C12.** (1) **A** (2) **S** (3) **R** (4) **T** (5) **A**. Order: 2, 4, 1, 5, 3.

**C13.** *I found the phishing email. The team blocked the domain, and I wrote the warning to all staff.*

**C14.** Problems (any two): it's the most common cliché answer; interviewers don't believe it; it's really a disguised strength; there's no real example; there's nothing about **improving**.
Model (64 words):
> *Honestly, I find it hard to say no when people ask for help, so I sometimes take on too much and my own work gets delayed. Last term, I missed a deadline because of it. Since then, I check my week before I agree to anything, and if I can't help immediately, I say when I can. It's working: I haven't missed one since.*

**C15.** **c** (present), **e** (present), **d** (past), **a** (past), **b** (future).

### Section D: Hard questions and full tasks

**D16.** Model (45 words):
> *I haven't used Splunk myself. I've used Microsoft Sentinel at university and written simple queries to search sign-in logs, so I understand how a SIEM works. I'd expect most of that to transfer, and I'd start with Splunk's free training and the team's saved searches.*

**D17.** (1) *told* (2) *would ask* / *'d ask* (3) *was* / *were* (4) *would reset* / *'d reset* (5) *check* (after *and*: *would* is understood) (6) *saw* (7) *would escalate* / *'d escalate*

**D18.** (a) **G** (b) **N**: you should know this from their website before the interview. (c) **N** in a first interview: it makes it sound as if holidays matter more than the work; ask HR at the offer stage. (d) **G** (e) **N**: it puts the panel on the spot; they can't tell you yet. (f) **G**

**D19.** Model (170 words):
> *In June, I was helping to prepare our quarterly security report for the board, and my task was to summarise the findings from an external penetration test of our customer portal. One finding was rated Critical, and the title said that all customer data was exposed. But when I read the evidence, I noticed that only one endpoint, the one for contact details, had returned another customer's data. The other endpoints the tester had tried had all returned "access denied". So I wrote a polite email to the tester. I didn't say he was wrong: I asked whether I'd understood the evidence correctly, and whether the rating reflected only the contact details endpoint. He checked, agreed, and changed the rating to High. Our developer fixed the real problem in forty minutes, and the board received an accurate report rather than an alarming one. What I learned is to let the evidence do the arguing: a polite question with the evidence attached changed the rating faster than any disagreement could have.*

**D20.** Model (about 250 words, not counting the greeting and sign-off; Bilal's version):
> *Dear Ms Adeyemi,*
>
> *I am writing to apply for the Graduate Cyber Security Analyst role at Merseyway Health Partnership, advertised on your website. I am a second-year BSc (Hons) Cyber Security student at Liverpool John Moores University, and for the past nine months I have worked part-time as a junior analyst in a security operations centre.*
>
> *You are looking for someone with experience investigating security issues. In my current role, I triage phishing reports and endpoint alerts every day. In June, while reviewing a penetration test report, I noticed that the evidence for a "Critical" finding showed only one affected endpoint. I raised it politely with the tester, who agreed and corrected the rating, and our developer fixed the real issue within forty minutes.*
>
> *The role also requires clear communication with non-technical staff. In September, I gave a five-minute phishing talk to around eighty colleagues from every department, using a real example and plain language. That afternoon, seven suspicious emails were reported, compared with about one on a normal day, and one of them was a genuine attack, which we blocked.*
>
> *I am particularly interested in Merseyway because your systems support clinics and patients directly. I would like my work to protect people who rely on those systems, often at the most difficult moments of their lives, and I believe healthcare is where clear, careful security communication matters most.*
>
> *Thank you for considering my application. I would welcome the opportunity to discuss how I could contribute to your team.*
>
> *Yours sincerely,*
>
> *Bilal Khan*

**Check:** a named person; an opening that says the role and who you are; **two** match paragraphs, each **starting with the requirement**, with one example and a **result**; a specific reason for this employer; a close; *Yours sincerely* (because you used her name).

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1** d **2** b **3** c **4** a **5** b **6** d **7** c **8** a

**Reasons:** (1) Projects are useful evidence; the others are usually left out in the UK. (2) An action verb and a measurable result. (3) **F**aithfully when you don't know the name. (4) *Since* + present perfect. (5) The action shows what **you** did. (6) Relevant and structured. (7) Honest + related knowledge + how you'd learn. Never bluff; don't just stop. (8) You should know that before the interview.

### Part B (2 marks each)

**9.** (½ each) (a) *I have two years' experience in IT support.* (b) *Please find attached my CV.* (c) *I look forward to hearing from you.* (d) *I have a good command of Python.* (or, better, evidence: *Python (used in three university projects)*)

**10.** (1 each) Examples: (a) *Resolved around 25 password reset requests a week, and reduced them by 30% with a self-service guide.* (b) *Delivered security awareness sessions to 45 new starters, with 90% positive feedback.* (Any action verb + what + a sensible result.)

**11.** (2) *I found the infected laptop. The team rebuilt it, and I wrote the report.* (1 for separating your part from the team's; 1 for correct, clear sentences.)

**12.** (2) Problems (1 for any two): a cliché that interviewers don't believe; it's a disguised strength; no example; no improvement. Better first sentence (1), for example: *Honestly, I sometimes find it hard to ask for help when I'm stuck, so I lose time trying to solve things alone.*

**13.** (½ each) (a) *noticed* (b) *would check* / *'d check* (c) *weren't* / *were not* (d) *would escalate* / *'d escalate*

### Part C (6 marks)

**14.** Model (157 words):
> *In July, during a morning stand-up, my colleague Fraser gave me a task about our Leeds firewall. He speaks very fast, and I didn't understand what he wanted, but everyone was waiting, so I nodded. That was my mistake: I didn't ask, and so I didn't do the task. That afternoon, the Leeds firewall failed, and forty people lost the VPN for an hour. The firewall would have failed anyway, but if I'd checked the logs that morning, we could have ordered a replacement earlier. As soon as I realised, I told Owen, our engineer, and Fraser exactly what had happened. Owen and I checked the logs together, found a hardware fault, and ordered the replacement that evening. Since then, I always confirm tasks before a conversation ends: "So, just to check, you'd like me to..." I haven't missed a task since. What I learned is that nodding costs more than four seconds of asking ever could.*

**Check against the marking points:**
1. **Situation:** July, stand-up, the task (two sentences).
2. **Honest about the mistake:** *I didn't understand... I nodded. That was my mistake.* Not hidden, not exaggerated (*would have failed anyway, but...*).
3. **Action with *I*:** *I told Owen and Fraser... Owen and I checked...*
4. **Result and change:** replacement ordered; new habit; no missed tasks since.
5. **Reflection:** *nodding costs more than...*
6. **Grammar and register:** past simple; one third conditional (*if I'd checked, we could have ordered*); professional but spoken; 130–170 words.

---

*End of Week 21 answers. Next week: after the incident: reported speech, the third conditional, and blameless reviews.*
