# English Week 6: Answers (with reasons)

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

**1.** (a) ***'ll*** (decision now) (b) ***are going to*** (a plan: we ordered it already) (c) ***is going to*** (prediction with evidence) (d) ***will*** (a promise).

**2.** (a) ***am meeting*** (an arrangement with a person and a time) (b) ***starts*** (a timetable).

**3.** (a) *When the patch **arrives**, we**'ll** install it.* (no *will* after *when*; *will* in the main part) (b) *I will **check** the logs.* (no *to*) (c) *Call me as soon as you **finish**.* (d) *It will **work** after the restart.* (no *-s*)

**4.** (a) *The attacker **will probably** try again.* (b) *The attacker **probably won't** use the same domain.* (*probably* after *will*, before *won't*)

**5.** *will definitely → will probably → may / might → is unlikely to.* (*may* and *might* are the same level.)

**6.** For example: (a) *We **expect to** finish the migration **by** Monday. I'll update you on Friday.* (b) *We've made changes that **make it much less likely** to happen again.*

**7.** (a) ***leave*** (b) ***finds*** (c) ***approves*** (or *has approved*). Reason: after *before / if / until*, use the present, not *will*.

---

## Day 2: Revision questions

**1.** (a) *You must **change**...* (no *to*) (b) *He **can** read the logs.* (no *-s*) (c) ***Can you** help me?* (no *do*) (d) *Analysts **must** escalate.* (never two modals together; choose one)

**2.** (a) ***mustn't*** (forbidden) (b) ***don't have to*** (not necessary) (c) ***mustn't*** (forbidden) (d) ***don't have to*** (not necessary).

**3.** (a) ***must*** (policy: no choice) (b) ***should*** (advice) (c) ***must*** (a rule with a time limit).

**4.** (a) ***can't be*** (nobody travels between two countries in ten minutes) (b) ***must be*** (strong evidence) (c) ***might be*** (not sure).

**5.** (a) ***We recommend turning on** MFA.* (or *We recommend that you turn on MFA.*) (b) ***We recommend updating** the server.*

**6.** For example: *If we don't fix this, an attacker **could** access sensitive data, which **could** cause serious damage to the business. We rate this as a **high** risk.*

**7.** *If a user reports a lost laptop, the analyst **must** disable the laptop's account **within 30 minutes**.*

---

## Day 3: Workshop

### Task 1: Marta's risk note

**(a)** (1) **What we found** (2) **Why it matters (details)** (3) **Likelihood** (4) **Impact** (5) **Overall risk** (6) **Recommendations** (7) **A kind close and a request**.

**(b)** *Anyone... **can** view and download every file*; *The price list and contracts **could** help a competitor*; (and *anyone who guesses it **can** view*). Any three uses of *can / could* about what someone is able to do.

**(c)** ***must***: moving the 14 internal documents is **necessary**, with a deadline. ***recommend***: making the whole folder private is the **best** idea, but the Marketing team decides how. ***may***: checking the logs is **optional**, but useful. Three strengths: rule, advice, option (like RFC 2119).

**(d)** *We have no evidence that anyone has accessed the internal files so far.* It's important because it's **honest**: it doesn't say "nobody accessed them" (Marta doesn't know that), and it doesn't say "someone probably did" (no evidence). It gives the reader the **right level of worry**.

**(e)** It's for the **relationship**. It says *this is a common mistake* (no blame) and gives a reason (*set up quickly for the launch*), then asks for one clear thing with a time (*by Friday*). Sophie and Leo feel **understood**, not attacked, so they're more likely to act.

**(f)** For example: *3 March*; *about 2,300 files*; *14 internal documents*; *two contracts*; *90 days*. Numbers make the note **exact**: the reader knows how big the problem is, and doesn't imagine it bigger (or smaller).

### Task 2: Bilal's draft, rewritten

One good version (compare with the note in "End of English, Chapter 28"):

> ***Subject:** Risk note — DEV-07 Jenkins login reachable from the internet — action needed today*
>
> *Hi Sophie, hi Dan,*
>
> *During today's external scan, we found that the Jenkins login page on DEV-07 (port 8080) is reachable from the internet, and that the default admin password still works. I tested it once, following our testing rules, and logged out at once.*
>
> *With admin access, an attacker **could** run commands on DEV-07. Because DEV-07 **can** reach our internal network, they **could** then try to move to other systems.*
>
> ***Likelihood:** high. Default Jenkins passwords are well known, and automated tools search for them.*
> ***Impact:** high. DEV-07 has access to internal systems and build secrets.*
> ***Overall risk:** high.*
>
> *We have **no evidence** so far that anyone else has logged in, but we **don't have** the Jenkins logs yet, so we **can't** confirm this.*
>
> ***Recommendations***
> *- The default password **must** be changed today.*
> *- We **recommend** blocking port 8080 from the internet.*
> *- Could you send us the Jenkins logs for the last 30 days?*
>
> *I know DEV-07 is a test server and was set up quickly. I'm happy to help with any of this.*
>
> *Thanks,*
> *Bilal*

Check that you fixed all ten problems: subject + greeting to both; no *!!!*; *the Jenkins login page on DEV-07*, not *your Jenkins*; *could run commands... could try to move*, not *hack our whole network*; likelihood + impact + rating; no "basic security" blame; *no evidence so far... can't confirm*, not *probably already inside*; *must* + *recommend*; no comma splices; a kind close and a request.

### Task 3 and Task 4: The `vpn-old` risk note

**Plan (Task 3), for example:**

| Part | Notes |
|---|---|
| What we found | external scan, 9 Feb; `vpn-old.northstar.example` (203.0.113.40) still online; replaced in December; 2023 software with a known vulnerability |
| Why it matters | attacker can run code without logging in → could then reach the internal network |
| Likelihood | **high**: public exploit code since last week; no login needed |
| Impact | **high**: the server can reach the internal network |
| What we don't know | if anyone has attacked it: no logs since December |
| Recommendations | **must** take it offline today/tomorrow; **should** / *recommend* check the server for signs of compromise; *may* want to check other old systems; request: confirm by a time |
| Kind close | *We know your team moved everyone to the new VPN in December, and this one was easy to miss.* |

**Example risk note (Task 4), about 200 words:**

> ***Subject:** Risk note — old VPN server still online with a known vulnerability — action needed today*
>
> *Hi Ravi,*
>
> *During this week's external scan (9 February), we found that the old VPN server, `vpn-old.northstar.example` (203.0.113.40), is still online. It runs a 2023 version of the VPN software with a known vulnerability (published in January 2026). An attacker **can** use it to run code on the server **without logging in**. Because the server **can** reach our internal network, an attacker **could** then move to other systems.*
>
> ***Likelihood:** high. Exploit code has been public since last week, and attackers **are likely to** scan for servers like this.*
> ***Impact:** high. The server has access to the internal network.*
> ***Overall risk:** high.*
>
> *The server hasn't sent any logs to our SIEM since December, so we **don't know** yet whether anyone has attacked it.*
>
> ***Recommendations***
> *- The server **must** be disconnected from the internet **today**.*
> *- We **recommend** checking it for signs of compromise before it is switched off for good. We can help with this.*
> *- You **may** want to check whether any other old systems were left online after the December move.*
>
> *We know your team moved everyone to the new VPN quickly, and an unused server is easy to miss. Could you let me know by 5 p.m. today when it's offline?*
>
> *Thanks,*
> *[Your name]*

Note *don't know yet* (honest) and *must... today* (because the exploit is public and there's no login).

### Task 5: Answers to the objections (examples)

- *"It's an old server. Nobody uses it."* → *I understand that nobody uses it, and that's good news: it means we **can** switch it off without stopping anyone's work. But attackers **don't have to** log in to use this vulnerability, and the server **can** still reach our network. So it's a real risk, even though it's unused.*
- *"We're very busy. Can it wait until next month?"* → *I know you're very busy this week. The full clean-up **can** wait. But the exploit is public, so the risk is **likely to** grow every day. Could we just disconnect it from the internet today? It **should** only take a few minutes, and we're happy to help with the rest next month.*

Notice: **agree first, then add** (*I understand... But...*); offer a **smaller** step that solves the urgent part.

---

## Day 4: Practice exercises

### Section A: The future

**A1.** (a) *I will **send**...* (no *to*) (b) *The patch will **fix**...* (no *-s*) (c) *She **will** call you...* (*will* never changes) (d) *We will **be able to** finish...* (never two modals together) (e) ***Will you help** me...?* (no *to*)

**A2.** (a) ***'ll look*** (decision now, an offer) (b) ***are going to replace*** (a plan made before) (c) ***is going to crash*** (evidence) (d) ***'ll send*** (an offer, decided now) (e) ***will make*** (an opinion: *I think*).

**A3.** (a) **timetable** (b) **arrangement** (c) **promise** (d) **plan** (e) **prediction with evidence** (f) **decision now**.

**A4.** (a) ***leaves*** (timetable) (b) ***is having*** (arrangement) (c) ***starts*** ... ***finishes*** (timetable) (d) ***are meeting*** (arrangement) (e) ***ends*** (timetable).
½ mark if you got 3 or 4 of the 5 right; 1 mark for all 5.

**A5.** (a) *The update **won't restart** the server.* / ***Will** the update **restart** the server?* (b) *They **aren't going to test** the backups this week.* / ***Are** they **going to test** the backups this week?* (c) *Bilal **isn't meeting** Priya at 3.* / ***Is** Bilal **meeting** Priya at 3?*

### Section B: Time clauses and certainty

**B6.** (a) ***arrives*** (b) ***finish*** (c) ***checks*** (d) ***tries*** ... ***will block*** (e) ***leave*** (f) ***restart***. Reason: present in the *when/if/until/before/after* part; *will* only in the main part, as in (d).

**B7.** (a) ***When** the vendor **releases** a patch, we'll test it.* (b) ***As soon as** I **get** the logs, I'll send them to you.* (c) ***Before** you **leave** the office, lock your screen.* (d) *We won't send the page **until** Kev **replies**.* (or *...until Kev has replied.*)
A comma after the *when* part when it comes **first**; no comma when it comes second.

**B8.**
- **100%:** *will definitely*
- **~80%:** *will probably*, *is likely to*
- **~50%:** *may*, *might*
- **~20%:** *probably won't*, *is unlikely to*
- **0%:** *definitely won't*

**B9.** (a) *The attacker **will probably** try again.* (b) *He **probably won't** use the same domain.* (c) *The service **will definitely** be down during the upgrade.* (d) ***It's unlikely that** customer data **was** taken.* (e) ***We expect to** finish by Friday.*

**B10.** For example:
(a) *We **expect to** finish the migration **by** Monday. I**'ll update** you on Friday afternoon.*
(b) *We**'ve made** changes that **make** it much **less likely** to happen again.*
(c) *I'm working on the website now, and I**'ll update** you **by** 3 p.m.* (Promise the update, not the fix.)
(d) *The training **should** reduce the number of people who click on phishing links. We**'re going to** run another test in three months to measure it.*

### Section C: Modal verbs

**C11.** (a) *You must **change**...* (b) *He **can** read...* (c) ***Can you** see the firewall logs?* (d) *She **can't** access the HR folder.* (e) *We **must** patch this server today.* (or *should*, if it's advice; but not both)

**C12.** (a) ***mustn't*** (b) ***don't have to*** (c) ***mustn't*** (d) ***don't have to*** (e) ***don't have to*** (f) ***mustn't***.
Reason: forbidden (DENY) → *mustn't*. Not necessary (optional) → *don't have to*.

**C13.** (a) **required**: you have no choice; always send it. (b) **strongly recommended**: do it, unless you have a very good reason not to. (c) **optional**: it's up to you. (d) **forbidden**: never accept them. (e) **strongly recommended not to**: don't use MD5, unless you have a very good reason.

**C14.** (a) ***can't be*** (b) ***must be*** (c) ***might be*** (d) ***can't be*** (e) ***must be*** (f) ***might be*** ... ***might be*** (or *could be* ... *could be*).
Remember: the opposite of *must be* (deduction) is ***can't be***, never ~~*mustn't be*~~.

**C15.** (1) ***can't*** (2) ***must*** (3) ***mustn't*** (4) ***Should*** (5) ***don't have to*** (6) ***won't be able to*** (7) ***'d better*** (8) ***could***.
½ mark for 5 to 7 correct; 1 mark for all 8.

### Section D: Risk and rules

**D16.** (a) **L, H** (b) **I, H** (c) **L, L** (d) **I, L** (e) **I, H** (f) **L, M**.

**D17.** For example:
(a) *One of our servers has a serious vulnerability. An attacker **could** use it to reach other systems on our network.*
(b) ***3 of our 40 servers** are missing the patch.*
(c) *This is a **high** risk, and it needs action **this week**.*
(d) *We have **no evidence so far** that anyone is inside, but we **haven't checked the logs yet**.*
Reason for (d): *probably not* and *definitely* are both guesses. Say what you know and what you don't.

**D18.** For example:
(a) ***If** a phishing email is sent to the CEO, the analyst **must** escalate to Tier 2 **immediately**.*
(b) *Analysts **mustn't** share alert details with anyone outside the SOC.*
(c) ***If** malware is found on a laptop, the analyst **must** isolate the laptop **within 10 minutes**.*
(d) ***Before** resetting a password by phone, the service desk **must** check the caller's employee ID.*

**D19.** Example (about 115 words):

> ***Subject:** Risk note — HR folder open to all staff — action needed today*
>
> *Hi Tom,*
>
> *During an internal audit on 10 February, we found that the HR folder on `fs-02` can be opened by **all 520 staff**. It contains 2024 salary spreadsheets and passport scans.*
>
> ***Likelihood:** medium. The folder isn't reachable from the internet, but any employee, or anyone who steals any staff password, **could** open it.*
> ***Impact:** high. It contains sensitive personal data, which we **might** have to report to the regulator if it's misused.*
> ***Overall risk:** high.*
>
> *We haven't checked the access logs yet, so we **don't know** if anyone has opened the files.*
>
> ***Recommendations:** IT **must** remove "Everyone" access **today**, and will check the logs. We **recommend** that HR reviews what is stored there.*
>
> *Happy to help. Thanks,*
> *Bilal*

**D20.** For example (about 55 words):

> *Hi Tom, quick one about some HR files. We found a folder with salary spreadsheets and passport scans that **anyone in the company can open**. We don't think anyone has looked at it, but we **don't know yet**. IT is going to lock it today. I**'ll call** you back **by 4** to tell you what we find.*

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1.** (a) *'ll*. A decision made now, as you speak.
**2.** (b) *is going to*. A prediction from evidence (you can see it coming).
**3.** (b) *replies*. After *as soon as*: present simple.
**4.** (c) an arrangement (people, a time, in a calendar).
**5.** (b) *He probably won't try again.* *probably* goes before *won't*.
**6.** (b) *mustn't*. It's forbidden.
**7.** (b) *can't be*. The negative of *must be* (deduction) is *can't be*.
**8.** (c) do it, unless you have a very good reason not to.

### Part B (2 marks each)

**9.** (½ each) (a) *You must **escalate** it.* (b) *The patch will **fix** it.* (c) ***Can he** read the logs?* (d) *We **must** patch it today.* (or *should*: one modal only)

**10.** (1 each) (a) *Don't close the ticket **until** Marta **checks** it.* (or *has checked*) (b) ***Before** you **leave**, lock your screen.* (or *Lock your screen before you leave.*)

**11.** (½ each) (a) ***mustn't*** (b) ***don't have to*** (c) ***mustn't*** (d) ***don't have to***.

**12.** (1 each) For example: (a) *We've made changes that **make** this kind of attack much **less likely**.* (b) *We **expect to** finish **by** Friday.* (or *We're on track to finish by Friday.*)
1 mark if it's honest (no promise about things you don't control) and grammatically correct.

**13.** (½ each) (a) **impact** (b) **likelihood** (c) **likelihood** (d) **impact**.

### Part C (6 marks)

**14.** Example (about 125 words):

> ***Subject:** Risk note — 12 Sales laptops without disk encryption — action needed by 20 Feb*
>
> *Hi Ravi, hi Lucy,*
>
> *Jess's laptop report (11 February) shows that **12 of our 412 laptops** have disk encryption turned off. All 12 belong to the Sales team.*
>
> ***Likelihood:** medium. Sales staff travel a lot, and we lost two Sales laptops last year.*
> ***Impact:** high. If an unencrypted laptop is lost or stolen, anyone **could** read the files on it, including customer contracts and prices.*
> ***Overall risk:** high.*
>
> ***Recommendations***
> *- IT **must** turn on encryption on all 12 laptops **by Friday 20 February**.*
> *- Lucy, could you ask your team to bring their laptops to IT this week?*
> *- We **recommend** that IT checks encryption every month.*
>
> *The two laptops lost last year were both encrypted, so the process works: these 12 just slipped through. Happy to help.*
>
> *Thanks,*
> *[Your name]*

Check against the marking points:
- **Structure (2):** found → likelihood → impact → overall → recommendations; the subject says what, and by when.
- **Modals (2):** *could read* (possibility); *must turn on* (necessary); *recommend* (advice). No *must to*, no two modals together.
- **Honest certainty (1):** numbers (*12 of 412*), dates with ***by***, no *will definitely be stolen*, no *!!!*.
- **Tone (1):** no blame (*slipped through*), a clear request to **each** person, an offer of help.

**Total: ____ / 24.** × 20 ÷ 24 = ____ / 20. Write it in [PROGRESS.md](../PROGRESS.md).
