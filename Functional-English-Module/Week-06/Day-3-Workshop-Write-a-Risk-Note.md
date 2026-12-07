# English Week 6, Day 3: Workshop: Write a Risk Note

**Type:** Workshop (read, correct, plan, write, speak)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, a pencil, a pen of a different colour, a timer, your phone (to record yourself)

---

## Yesterday, today, tomorrow

- **Yesterday:** **modal verbs**: *can/could* (ability, possibility), *must/have to* (rules), ***mustn't*** (forbidden) vs ***don't have to*** (not necessary), *should* and *We recommend* (advice), *may/might* (possibility), *must be / can't be* (deduction), **risk = likelihood × impact**, RFC 2119. The escalation page: five rules, and one line that isn't a rule.
- **Today:** the workshop. You read a model **risk note**, fix Bilal's angry first draft, and write your own risk note from scan results. Then you explain the risk out loud to a developer who doesn't want to hear it.
- **Tomorrow:** 20 practice exercises.

## Our story: Just a test server (English, Chapter 28)

Every month, the SOC ran an **external scan**[N1]: a scan of Northstar's systems from the internet, to see what an attacker could see. On Monday, Bilal ran it for the first time, with Jess watching.

Most of the results were normal. And then one wasn't.

> *dev-07.northstar.example — port 8080 open — Jenkins 2.3xx — login page accessible from internet*

Jenkins: an automation server that developers use to build and deploy code. Bilal opened the login page in a safe browser and, following the SOC's testing rules, tried the vendor's **default** username and password, once.

It worked. He was in. Full admin.

He logged out at once. His hands were cold. From that page, an attacker could run any command on the server. And the server, he saw from the network diagram, could reach the internal network.

The owner was Dan.

Bilal remembered the scanner message from Week 2. *You have permission?* He remembered Dan's cold reply. This time, he thought, he would do it **properly**. A formal risk note, to Dan and to his manager, Sophie Clarke, Head of Development.

He wrote it fast, because he was angry. Not at Dan exactly. At the danger.

> *Dan, your Jenkins on DEV-07 is open to internet with default password!!! This is a critical vulnerability, any hacker can take full control and hack our whole network. You must fix it immediately. You should never use default passwords, this is very basic security. Hackers are probably already inside.*

He showed it to Jess before he sent it. Jess read it and winced.

"Every word is true except two," she said. "But Dan will stop reading after *!!!*. And Sophie will spend the next hour defending her team instead of fixing the server." She pointed at the screen. "And *hackers are probably already inside*: do you **know** that?"

"No," Bilal admitted. "I don't know that."

"Then don't say it. Say what you know, and how sure you are. Yesterday's lesson, right?" She smiled. "Write it so that Dan **wants** to fix it, not so he wants to fight you."

> **Big question for you:** Bilal was right about the danger. But Jess said his message would make the problem **slower** to fix, not faster. Why do people defend themselves when they feel attacked, even when they know they're wrong? How do you tell someone about a serious problem in **their** work, so that they fix it instead of fighting you?

---

## How to work today

1. Do the five tasks **in order**.
2. Write in your notebook, or in an email draft (don't send it!).
3. Use a **different colour** to check.
4. Check Tasks 1 and 2 with [Answers.md](Answers.md), section **Day 3: Workshop**.
5. Mark yourself honestly at the end.

---

## Task 1: Read and label (15 minutes)

Here is a risk note that Marta wrote last year. Read it twice.

> **Subject: Risk note — Public file share on marketing-assets storage — action needed this week**
>
> *Hi Sophie, hi Leo,*
>
> ***(1)** During our monthly external scan on 3 March, we found that one of the Marketing team's cloud storage folders (`marketing-assets`) is public. Anyone with the link, or anyone who guesses it, can view and download every file in it.*
>
> ***(2)** The folder contains about 2,300 files. Most are images for the website, which are meant to be public. However, we also found 14 internal documents, including a price list for partners and two contracts.*
>
> ***(3)** **Likelihood:** medium. The folder name is easy to guess, and automated tools search for public storage like this every day. We have no evidence that anyone has accessed the internal files so far.*
> ***(4)** **Impact:** medium. The price list and contracts could help a competitor, and the contracts contain partners' names and signatures.*
> ***(5)** **Overall risk:** medium.*
>
> ***(6)** **Recommendations***
> *- The 14 internal documents **must** be moved to a private folder **this week**.*
> *- We **recommend** making the whole folder private and sharing public images through the website instead.*
> *- You **may** want to check the access logs for the last 90 days. We're happy to help with this.*
>
> ***(7)** We know the folder was set up quickly for last year's product launch, and this is a common mistake with cloud storage. Could you let us know by Friday when the documents have been moved?*
>
> *Thanks,*
> *Marta*

Answer in your notebook:

(a) Give each numbered part a name. Choose from: **Likelihood, Impact, What we found, Overall risk, Why it matters (details), Recommendations, A kind close and a request**.
(b) Find **three** modal verbs that describe what an attacker or a competitor **can/could** do.
(c) In the recommendations, Marta uses ***must***, ***recommend*** and ***may***. Why is each one at a different strength?
(d) Find **one** sentence that says what Marta **doesn't** know. Why is it important?
(e) Part 7 is not about the risk. What is it for? How does it make Sophie and Leo feel?
(f) Find **two** places where Marta uses numbers. Why do numbers help?

---

## Task 2: Fix Bilal's draft (15 minutes)

Here is Bilal's draft again:

> *Dan, your Jenkins on DEV-07 is open to internet with default password!!! This is a critical vulnerability, any hacker can take full control and hack our whole network. You must fix it immediately. You should never use default passwords, this is very basic security. Hackers are probably already inside.*

Find and fix these problems:
1. **No subject line**, and no greeting to Sophie.
2. ***!!!*** and capital-letter-style shouting.
3. ***your Jenkins***: it sounds personal. Describe the **system**, not the person.
4. ***any hacker can... hack our whole network***: exaggeration. What can an attacker **actually** do, and what **could** they do next?
5. ***critical***: is it? Give **likelihood** and **impact** separately, then a rating.
6. ***You should never use default passwords, this is very basic security.***: blame, and it makes Dan feel stupid. Remove it.
7. ***Hackers are probably already inside.***: a guess written as a likely fact. Replace it with what you **know** and what you **don't know**.
8. **No clear recommendations**: what **must** happen, and what **should** happen?
9. **Comma splices** (*...vulnerability, any hacker...*; *...passwords, this is...*).
10. **No kind close**, no request with a time.

Rewrite it using Marta's structure. Keep it **under 200 words**.

---

## Task 3: Plan your risk note (15 minutes)

Now write a risk note about a **different** finding. Here are your scan notes:

> *External scan, 9 Feb. Host: `vpn-old.northstar.example` (203.0.113.40). Old VPN server, replaced in December, but still online. Running VPN software version from 2023 — vendor says it has a known vulnerability (CVE published Jan 2026, "allows remote attackers to run code without logging in"). Public exploit code available online since last week. Server can reach internal network (checked network diagram). Owner: IT Infrastructure team (manager: Ravi Patel). We do not know if anyone has attacked it — no logs sent to SIEM since December. Nobody uses it — all staff moved to the new VPN in December.*

Plan using these questions:

| Part | Your notes |
|---|---|
| **What we found** | What, where, when? |
| **Why it matters** | What can an attacker do? What could they do next? |
| **Likelihood** | High / medium / low? **Why?** (Is there a public exploit? Is it easy?) |
| **Impact** | High / medium / low? **Why?** |
| **What we don't know** | Be honest. |
| **Recommendations** | What **must** happen? By when? What **should** happen? What **may** be useful? |
| **Kind close** | Something that makes Ravi's team want to help. A request with a time. |

---

## Task 4: Write it (20 minutes)

Write the full risk note as an email to **Ravi Patel**.

- **Subject line** that says what and how urgent.
- **150 to 220 words.**
- **Modal verbs**: *can/could* for what an attacker is able to do; *must* for necessary actions; *should / We recommend* for advice; *may/might* for possibilities.
- **Certainty words** from Day 1 (*likely, we have no evidence, we don't know yet*).
- **Separate likelihood and impact**, then an overall rating.
- **No exaggeration**, no blame, no *!!!*.
- **Polite request** with a deadline.

**Check it:**
- [ ] Modal + basic verb (no *to*, no *-s*): *must remove*, *could run*.
- [ ] ***mustn't*** and ***don't have to*** used correctly (if you used them).
- [ ] Every "could" is something possible, not a guess written as a fact.
- [ ] Likelihood, impact and overall risk all have a **reason**.
- [ ] Recommendations are clear: **who**, **what**, **by when**.
- [ ] The tone would make **you** want to fix it, if you were Ravi.

---

## Task 5: Explain it out loud (15 minutes)

Risk notes are often followed by a **call**. The owner wants to talk. And often, they push back[N2].

1. **Prepare** a 60-second spoken explanation of your risk note for Ravi. Use: *We found... An attacker could... We think the risk is high because... We need to... Could you...?*
2. **Prepare answers** to two objections[N3]:
   - *"It's an old server. Nobody uses it. It's not a real risk."*
   - *"We're very busy this week. Can it wait until next month?"*
   Use modal verbs and certainty words. Stay calm and friendly.
3. **Record** yourself: the 60-second explanation, then your two answers. (If you can, ask a friend to play Ravi and say the objections.)
4. **Listen**, and check:
   - Calm and clear, or nervous and fast?
   - Did you use *could*, *must*, *likely*?
   - Did you **agree** with something before you disagreed? (*I understand that nobody uses it. But...*)
5. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 6, Risk explanation + objections, 2 minutes, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Structure** | no clear parts | some parts missing | found, why, likelihood, impact, rating, recommendations, close |
| **Modal verbs** | many mistakes | 1 or 2 mistakes | all correct, right strength |
| **Accurate, not exaggerated** | guesses as facts, exaggeration | one or two problems | calm, factual, honest about unknowns |
| **Tone** | blame or shouting | a bit cold or defensive | respectful; makes the reader want to help |
| **Speaking** | did not record | recorded once | recorded twice; handled both objections calmly |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Task 1: read Marta's risk note and answered (a) to (f).
- [ ] Task 2: rewrote Bilal's draft (under 200 words).
- [ ] Task 3: planned my risk note about the old VPN server.
- [ ] Task 4: wrote it (150 to 220 words) and checked it.
- [ ] Task 5: explained it aloud, answered two objections, recorded twice.
- [ ] Marked myself and wrote my mark in PROGRESS.md.
- [ ] Added new mistakes to my "My mistakes" page.

## Skill tip

**Agree, then add.** When someone pushes back (*"It's just a test server"*), don't say *"No, you're wrong."* Find something true in what they said, agree with it, and then add your point: *"You're right that it's only a test server. But it can reach the internal network, so an attacker could use it to get to production."* It's not a trick. It shows you listened. People listen back.

## Study tip

**Read real vendor advisories.** Search for a recent security advisory from a big vendor (Microsoft, Cisco, Fortinet, Atlassian). Find the sections on **impact**, **severity** and **recommendations**. Underline every modal verb. You'll see *could allow*, *must upgrade*, *should apply*, *may be affected* again and again: the same language as today.

---

## Connections: how today links to everything else

- **Days 1 and 2:** certainty words (*likely, no evidence*), *will/going to*, and modal verbs. All used in one document.
- **Week 2:** good technical questions, and the first conversation with Dan. This time, Bilal starts better.
- **Week 9:** reading CVEs and advisories: *allows remote attackers to execute arbitrary code*.
- **Week 17:** a pentest finding is a longer, more formal risk note: title, severity, description, impact, evidence, recommendation.
- **Week 19:** handling disagreement in meetings: *agree, then add*.

## End of English, Chapter 28

Bilal's second draft took forty minutes. He sent it to Dan and Sophie at 15:10.

> ***Subject:** Risk note — DEV-07 Jenkins login reachable from the internet — action needed today*
>
> *Hi Sophie, hi Dan,*
>
> *During today's external scan, we found that the Jenkins login page on DEV-07 is reachable from the internet, and that the default admin password still works. (I tested it once, following our testing rules, and logged out at once.)*
>
> *With admin access, an attacker **could** run commands on DEV-07. Because DEV-07 **can** reach our internal network, they **could** then try to move to other systems.*
>
> ***Likelihood:** high. Default Jenkins passwords are well known, and automated tools look for them.*
> ***Impact:** high. DEV-07 has access to internal systems and build secrets.*
> ***Overall risk:** high.*
>
> *We have **no evidence** so far that anyone else has logged in, but we **don't** yet **have** the Jenkins logs to confirm this.*
>
> ***Recommendations***
> *- The default password **must** be changed **today**.*
> *- We **recommend** blocking port 8080 from the internet.*
> *- Could you send us the Jenkins logs for the last 30 days?*
>
> *I know DEV-07 is a test server and was set up quickly. Happy to help with any of this.*
>
> *Thanks,*
> *Bilal*

At 15:24, Dan replied. Not to Bilal. To **everyone**: Bilal, Sophie, Jess and Marta.

> *Oh no. That's my fault: I set it up in a rush before Christmas and forgot. Password changed, port closed (15:20). Logs attached. Thanks Bilal, really clear note, and thanks for not making me feel like an idiot. Lesson learned.*

Jess walked over to Bilal's desk with her phone in her hand, showing him the reply.

"Fourteen minutes," she said. "From your email to fixed. Do you know how long it usually takes to get Development to fix something?"

Bilal shook his head.

"Three weeks," said Jess. "And six angry emails." She put her phone away. "Clear is better than angry, yeah?"

That evening, Marta checked the Jenkins logs. Nobody else had logged in. Bilal felt something loosen in his chest that had been tight since 11 a.m.

*We have no evidence that anyone else has logged in.* Now, it was more than "no evidence". Now, they knew.

---

## A word for you before you sleep

Today you wrote one of the most useful documents in security: a short note that tells someone their system is at risk, and what to do about it, in a way that makes them **want** to fix it. You used modals for what is possible and what is necessary, certainty words for what you know and don't know, and a calm tone instead of *!!!*. And in the story, it worked in fourteen minutes. Tomorrow: practice.

---

## Notes (hard words explained)

- **[N1] External scan:** a scan of an organisation's systems **from the internet**, to see what an outside attacker could find and reach.
- **[N2] Push back:** (informal) to disagree with or resist a request or an idea. *The developers pushed back on the deadline.*
- **[N3] Objection:** a reason that someone gives for not agreeing. *He raised an objection.*
