# English Week 6, Day 2: Modal Verbs: Rules, Advice and Risk

**Type:** Lecture
**Time:** about 1 hour 20 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** the future: *will, going to*, arrangements, timetables, time clauses (*When the patch **arrives**...*), the **certainty scale**, and careful promises. Graham: *"The most honest answer I've had from IT in ten years."*
- **Today:** **modal verbs**: *can, could, must, have to, mustn't, don't have to, should, may, might*. How to write **rules**, give **advice**, and describe **risk**: how likely, how bad.
- **Tomorrow:** the workshop. You'll write a **risk note** with recommendations.

## Our story: Mustn't (English, Chapter 27)

On Thursday, Bilal and Marta sat down to finish the escalation page. Five rules. One page. Priya wanted it by the end of the month.

Bilal had written the rules on Tuesday night. He was proud of them. He read them aloud.

> *1. If money or bank details are involved, the analyst must to escalate immediately.*
> *2. If an admin account is created by unknown person, analyst should must call Tier 2.*
> *3. If data is leaving the company, the analyst can escalate.*
> *4. If there are signs of ransomware, analyst don't have to wait for more information.*
> *5. Analysts don't have to close any alert about a director without asking.*

Marta was quiet. Then she read Rule 5 aloud, slowly.

"*Analysts don't have to close any alert about a director without asking.*" She looked at him. "What do you want this rule to say?"

"That they can't close it. It's forbidden. They have to ask first."

"Then it says the opposite," said Marta. "*Don't have to* means: *it's not necessary*. You **can** if you want, but you don't need to. So your rule says: *you don't need to close director alerts*." She tapped the screen. "A new analyst reads this at 3 a.m., and does nothing. The director's account is compromised, and nobody looks at it until the morning."

Bilal felt cold. One small word. *Mustn't* and *don't have to*. In Urdu, both felt almost the same in his head.

At that moment, Dan walked past with a coffee, stopped, and read the screen over their shoulders.

"Oh, nice, an RFC," he said.

"A what?" said Bilal.

"An RFC. You know, like the internet standards. They have this whole thing about *MUST*, *SHOULD* and *MAY*. In capitals. RFC 2119. Every protocol uses it. *MUST* means you have no choice. *SHOULD* means you'd better have a very good reason not to. *MAY* means it's up to you." He sipped his coffee. "Engineers have been arguing about those three words for thirty years. You're in good company." And he walked away.

Marta watched him go. "Dan is annoying," she said. "But he's right."

> **Big question for you:** *Mustn't* means "it's forbidden". *Don't have to* means "it's not necessary". They look almost the same, and they mean almost the opposite. In a rule that people follow at 3 a.m., under stress, one word can decide what happens. How careful should we be with words that **tell people what to do**? Who is responsible if a rule is misunderstood: the person who wrote it, or the person who read it?

---

## Today's goals

By the end of today, you will be able to:

1. Use modal verbs correctly: modal + **basic verb** (no *to*, no *-s*).
2. Talk about **ability and possibility**: *can, could*.
3. Talk about **obligation**: *must, have to, need to*; and the big difference between ***mustn't*** and ***don't have to***.
4. Give **advice** and **recommendations**: *should, ought to, we recommend*.
5. Talk about **probability**: *may, might, could*; and **deduction**: *must be, can't be*.
6. Describe **risk**: likelihood and impact, without exaggeration.
7. Write clear **rules** (and know the RFC 2119 words: MUST, SHOULD, MAY).

---

## Part 1: How modal verbs work

**Modal verbs**[N1] (*can, could, must, should, may, might, will, would, shall*) have **three special rules**:

| Rule | ❌ | ✅ |
|---|---|---|
| 1. Modal + **basic verb** (no *to*) | *You must **to** escalate.* | *You must escalate.* |
| 2. **No -s** for *he/she/it* | *He **cans** read it. It **musts** be...* | *He can read it. It must be...* |
| 3. Negatives and questions **without** *do* | *He **doesn't can**... **Do** you can...?* | *He **can't**... **Can** you...?* |

**Two modals together? Never.** ❌ *should must, will can, might can*. Use another form: *will **be able to***, *should **have to***.

(*have to* and *need to* are **not** true modals. They act like normal verbs: *He **has to** go. Does he **have to** go? He **doesn't have to** go.*)

---

## Part 2: Ability and possibility: *can, could*

| Modal | Meaning | Example |
|---|---|---|
| ***can*** | ability; something is possible | *Bilal **can** read Python. An attacker **can** read these files.* |
| ***can't*** | not able; not possible | *Users **can't** change their own permissions.* |
| ***could*** | past ability | *Before the update, anyone **could** log in as admin.* |
| ***could*** | possibility (present or future), less certain | *An attacker **could** use this to steal data.* |
| ***be able to*** | ability, in tenses where *can* doesn't work | *After the fix, attackers **won't be able to** read the files.* |

In security writing, ***can*** and ***could*** describe what an **attacker** is able to do:
- *An attacker **can** read any file on the server.* (it's possible now; it's a fact about the vulnerability)
- *An attacker **could** use these credentials to access the VPN.* (a possible next step)

---

## Part 3: Obligation: *must, have to, need to*

| Modal | Meaning | Example |
|---|---|---|
| ***must*** | it's necessary; it's a rule (often from the writer, or in written rules) | *Analysts **must** escalate any incident involving money.* |
| ***have to*** | it's necessary (often a rule from outside) | *We **have to** report data breaches to the regulator within 72 hours.* |
| ***need to*** | it's necessary (softer, practical) | *We **need to** patch this server this week.* |

In everyday speech, *must* and *have to* are very close. In **written rules and policies**, *must* is the standard.

### The big trap: *mustn't* vs *don't have to*

| | Meaning | Example |
|---|---|---|
| ***mustn't*** (*must not*) | it's **forbidden**[N2]. Don't do it! | *You **mustn't** share your password.* (never!) |
| ***don't have to*** / ***don't need to*** | it's **not necessary**. You can, but you don't need to. | *You **don't have to** escalate false positives.* (no need) |

Think of it like **access control**:
- *mustn't* = **DENY**
- *don't have to* = **optional**

Bilal's Rule 5, fixed: *Analysts **mustn't** close any alert about a director without asking Tier 2.*

---

## Part 4: Advice and recommendations: *should*

| Modal / phrase | Strength | Example |
|---|---|---|
| ***should / shouldn't*** | advice: the right thing to do | *You **should** enable MFA. You **shouldn't** reuse passwords.* |
| ***ought to*** | same as *should* (a little more formal, less common) | *We **ought to** review these accounts.* |
| ***had better*** (*'d better*) | strong advice, often with a warning | *We**'d better** patch this before the weekend.* |
| ***We recommend (that) you...*** / ***We recommend + -ing*** | formal; used in reports | ***We recommend** enabling MFA on all accounts.* |

### *should* vs *must*

- ***must*** = no choice. A rule. *You **must** use MFA* (the system won't let you in without it).
- ***should*** = the best choice, but people can decide. *You **should** use a password manager* (we strongly advise it).

**Don't** say *must* when you mean *should*. It makes people defensive, and in security reports, the client decides, not you. **Don't** say *should* when you mean *must*. Important rules become optional.

### RFC 2119: the engineers' version

Many internet standards (RFCs) use these words, in **capitals**, with exact meanings:

| RFC word | Meaning | Plain English |
|---|---|---|
| **MUST** / **MUST NOT** | an absolute requirement | *must / mustn't* |
| **SHOULD** / **SHOULD NOT** | strongly recommended; only ignore with a very good reason | *should / shouldn't* |
| **MAY** | truly optional | *can / don't have to* |

When you read protocol documentation, these words are **rules**, not style. Now you know what they mean.

---

## Part 5: Probability and deduction

### Possibility: *may, might, could*

All three mean "**possible**, maybe 30–50%". In most cases, you can use any of them.

> *The attacker **may** have other accounts.*
> *This alert **might** be a false positive.*
> *The malware **could** spread to other servers.*

***may not*** and ***might not*** = possibly not. (But ***can't*** is different: see below.)

### Deduction: *must be, can't be*

**Deduction**[N3] = using evidence to reach a conclusion. Analysts do this all day.

| Modal | Meaning | Example |
|---|---|---|
| ***must be*** | I'm almost sure it's true (from evidence) | *The login came from Amsterdam, but Amira was in Liverpool. It **must be** the attacker.* |
| ***can't be*** | I'm almost sure it's **not** true | *It **can't be** a false positive: the file hash is on three malware lists.* |
| ***might / may / could be*** | I'm not sure | *It **might be** a VPN user. Let's check.* |

⚠️ For deduction, the negative of *must be* is ***can't be***, not ~~*mustn't be*~~.

---

## Part 6: The language of risk

A **risk**[N4] has two parts:
- **Likelihood**: how **probable** is it that something bad happens?
- **Impact**: how **bad** would it be if it happened?

**Risk = likelihood × impact.** This is the basis of almost every risk assessment in security.

### Words for likelihood

| High | Medium | Low |
|---|---|---|
| *is likely to, will probably, is easy to exploit, is being actively exploited* | *could, may, might, is possible* | *is unlikely to, would be difficult to, requires special access* |

### Words for impact

| High | Medium | Low |
|---|---|---|
| *full control of, all customer data, serious financial loss, stop the business* | *some data, a single system, limited access* | *minor, no sensitive data, only internal information* |

### A risk statement

A good risk statement says **what could happen**, **how likely**, **how bad**, and often **why**, in a calm, factual tone.

> *The test server `DEV-07` is accessible from the internet and uses the default admin password. An attacker **could** easily log in and take full control of the server. Because the server **can** reach our internal network, the attacker **could** then move to other systems. We rate this risk as **high**: it is **easy to exploit**, and the **impact could be serious**.*

### Don't exaggerate

| ❌ Exaggerated (makes people stop listening) | ✅ Accurate |
|---|---|
| *Hackers will destroy the whole company!* | *An attacker could gain access to internal systems.* |
| *This is a catastrophe!* | *This is a high risk that needs action this week.* |
| *Everything is vulnerable!* | *Three of our 40 servers are affected.* |

> 💭 **Pause and think:** A security analyst who says "critical!" every day is like a car alarm that never stops: after a week, nobody listens. The power of your words comes from using strong words **only** when they're true. What does that mean for how you write every alert, every ticket, every report?

---

## Part 7: Writing rules

When you write **rules** (policies, procedures, escalation pages), make them clear enough for a tired person at 3 a.m.

| Do | Example |
|---|---|
| Start with the **condition** (*If...* / *When...*) | ***If** an unknown admin account is created, ...* |
| Use ***must*** for rules; ***mustn't*** for forbidden actions | *... the analyst **must** escalate to Tier 2 within 15 minutes.* |
| Use ***should*** only for advice | *The analyst **should** also disable the account, if possible.* |
| Say **who** and **when** exactly | *the on-call Tier 2 analyst; within 15 minutes* |
| One rule, one action | |

---

## Summary (read twice)

- **Modals:** + **basic verb** (no *to*, no *-s*), no *do* in negatives/questions, never two modals together.
- ***can / could***: ability and possibility. *An attacker **can** read the files. An attacker **could** use them to...*
- ***must / have to / need to***: necessary. ***mustn't*** = forbidden (DENY). ***don't have to*** = not necessary (optional). Don't confuse them!
- ***should***: advice. ***We recommend + -ing***: formal advice. *must* = rule; *should* = best choice.
- **RFC 2119:** **MUST** (rule), **SHOULD** (strongly recommended), **MAY** (optional).
- ***may / might / could***: possible. ***must be***: almost sure (yes). ***can't be***: almost sure (no).
- **Risk = likelihood × impact.** Be calm and accurate. No exaggeration.
- **Rules:** condition first, *must/mustn't*, who and when, one action each.

---

## Checklist: tick when done

- [ ] Fixed the five rules in Bilal's draft (in the story).
- [ ] Wrote five sentences with *mustn't* and five with *don't have to*, about security at work or university.
- [ ] Wrote three *should* and three *We recommend + -ing* sentences.
- [ ] Wrote three deductions with *must be* and three with *can't be*, from imaginary evidence.
- [ ] Wrote one risk statement (4 sentences) about a real risk in my own life (my laptop, my accounts, my home Wi-Fi).
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Read the RFC words in real docs.** Next time you read documentation for a protocol or an API, look for **MUST**, **SHOULD** and **MAY**. Notice how much the meaning of the spec depends on them. Developers and security testers check these words carefully: if a spec says *SHOULD* and an implementation doesn't do it, that's a weakness, but not always a bug.

## Study tip

**Turn rules into your own words.** Find a policy at your university (an IT acceptable-use policy, a plagiarism policy). Find five sentences with *must*, *should* or *mustn't*. Rewrite each one in simple words: *This means I can't...* / *This means I don't have to...* It's English practice, and you'll learn the rules too.

---

## Revision questions

1. Correct the mistakes: (a) *You must to change your password.* (b) *He cans read the logs.* (c) *Do you can help me?* (d) *Analysts should must escalate.*
2. *mustn't* or *don't have to*? (a) *You ____ share your password with anyone.* (b) *You ____ escalate false positives. Just close them.* (c) *Visitors ____ enter the server room alone.* (d) *You ____ come to the office on Fridays. You can work from home.*
3. *must* or *should*? (a) *All laptops ____ have encryption. It's company policy.* (b) *You ____ use a password manager. It makes life easier.* (c) *Staff ____ report lost laptops within one hour.*
4. Complete with *must be*, *can't be* or *might be*: (a) *The login came from two countries in ten minutes. It ____ the real user.* (b) *The file hash is on five malware lists. It ____ malware.* (c) *I'm not sure who owns this IP. It ____ a partner company.*
5. Rewrite in formal report style with *We recommend*: (a) *You should turn on MFA.* (b) *You should update the server.*
6. Rewrite without exaggeration: *If we don't fix this, hackers will steal everything and the company will die!*
7. Write a rule (one sentence) for this: *If a user reports a lost laptop, the analyst has no choice: disable the laptop's account within 30 minutes.*

## Homework

1. **Your security rules.** Write **five rules** for your own digital life (your laptop, your phone, your accounts). Use *must*, *mustn't*, *should*, *don't have to* correctly. Example: *I mustn't reuse my university password on other websites.*
2. **A deduction story.** Write 5 to 6 sentences like a detective: some evidence, and your conclusions with *must be*, *can't be*, *might be*. Example: *The laptop sent 2 GB of data at 3 a.m. Nobody was in the office. It can't be a user...*
3. **Say it.** Read your rules aloud, stressing the modal verbs: *You **MUSTn't**...*. Record them.

---

## Connections: how today links to everything else

- **Yesterday:** *will, going to*, and the certainty scale. *May, might, could* belong to both lessons.
- **Week 11:** conditionals: *If the input **isn't** validated, an attacker **could**...* Modals + *if* = the language of vulnerabilities.
- **Week 14:** bug reports: *Expected: the user **should** see an error. Actual: the user **can** see other users' data.*
- **Week 17:** security reports: risk ratings, impact, and recommendations (*We recommend...*).
- **Week 22:** *should have, could have, might have*: modals about the past, for post-incident reviews.

## End of English, Chapter 27

They rewrote the five rules together. It took an hour. Marta argued with him about every word, and Bilal argued back, and twice he won.

> **When to escalate (for Tier 1 analysts)**
>
> *1. If an alert involves **money, payments or bank details**, you **must** escalate to Tier 2 immediately.*
> *2. If an **admin account** is created, and you **can't** confirm who created it within 15 minutes, you **must** escalate to Tier 2.*
> *3. If you see **data leaving** the company to an unknown destination (over 500 MB), you **must** escalate to Tier 2.*
> *4. If you see **any sign of ransomware** (see the list below), you **must** escalate immediately. You **don't have to** wait for more evidence.*
> *5. You **mustn't** close any alert about a **director's account** without Tier 2's agreement.*
>
> *In all other cases, you **should** use your judgement. If you're not sure, ask. Nobody will be angry with you for asking.*

The last line was Bilal's. Marta wanted to delete it. "It's not a rule," she said.

"No," said Bilal. "But it's the most important line. On my first day, I sat for an hour and didn't ask. Because I thought someone would be angry."

Marta looked at the line for a long time. Then she left it.

That evening, Kev finally sent his list of ransomware signs, with a message: *Sorry mate, been mental this week. Here you go. Nice rules btw. Rule 5 is gonna make the directors' PA very annoyed 😂*

Bilal didn't know what a PA was. He looked it up. *Personal assistant.* Then he understood, and laughed.

---

## A word for you before you sleep

Modal verbs are small, but they carry the most important meanings in professional English: what is **allowed**, what is **forbidden**, what is **advised**, what is **possible**, and how **bad** it could be. Today you learned the difference between *mustn't* and *don't have to*: one small change, and a rule means the opposite. Every policy, every RFC, every security report depends on these words. Tomorrow: the workshop. Your first risk note.

---

## Notes (hard words explained)

- **[N1] Modal verb:** a special helper verb that shows ability, possibility, necessity or advice: *can, could, must, should, may, might, will, would, shall*.
- **[N2] Forbidden:** not allowed; against the rules. *It is forbidden to share passwords.*
- **[N3] Deduction:** reaching a conclusion from facts and evidence, like a detective. *From the evidence, I deduce that...*
- **[N4] Risk:** the chance that something bad will happen, and how bad it would be. In security: *likelihood × impact*.
