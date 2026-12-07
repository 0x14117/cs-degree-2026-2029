# English Week 11, Day 2: Conditionals: *If the input isn't checked, an attacker can...*

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours, your grammar card

---

## Yesterday, today, tomorrow

- **Yesterday:** **the passive voice**: *be* + past participle in every tense, when to name the agent, active or passive for a reason, and the difference between the **honest** passive (*I don't know who*) and the **evasive** passive (*Mistakes were made*). Rule 214 was added using Ravi's account, but Ravi hadn't added it.
- **Today:** **conditionals**: sentences with ***if***. How English shows whether a condition is **always true**, **really possible**, or **imagined**, and why choosing the wrong one can tell your reader something false.
- **Tomorrow:** the workshop: **explain a vulnerability** with cause, condition and effect, using the passive and conditionals together.

## Our story: Monitor mode (English, Chapter 52)

On Tuesday, after the Easter weekend, Dan came to the SOC with his laptop open and a strange expression: half proud, half embarrassed.

"I found a bug," he said. "In my own code. Before anyone else did." He turned the screen towards Bilal and Kev. "TimeTrack. The timesheet app. The search box on the managers' page."

He typed a name into the search box, and then, after it, a single quotation mark: `Owen'`. The page didn't show Owen's timesheets. It showed an error, a long red message from the database.

"SQL injection," said Kev, sitting up. "Classic."

"Classic," Dan agreed, unhappily. "I built that query by sticking the user's text straight into the SQL. Five years ago. I knew better even then." He closed the error. "It's only on the internal network, and only managers can see the page. But if a manager's account **were** stolen, the attacker **could** read every timesheet in the company. Names, hours, sick days."

"Write it up," said Kev. "Bilal, help him with the words. Dan writes code like a poet and tickets like a ransom note."

Dan's first line said:

> *If the attacker will put a quote in the search, he can see all the data.*

And Kev, reading over their shoulders, added his own comment in the chat:

> *If we had a WAF in front of TimeTrack, this wouldn't be a problem.*

Marta read both, standing behind them, and asked one question about Kev's sentence.

"Do we have a WAF in front of TimeTrack?"

"We do, actually," said Dan. "Ravi put one in last year. In **monitor mode**. It logs attacks. It doesn't block them."

Marta turned to Kev. "Then your sentence is false. *If we had a WAF* means *we don't have one*. That's what the grammar says: the past tense, *had*, after *if*, tells the reader it's **imaginary**. Priya reads that, she thinks we don't have a WAF, she asks for money to buy one."

Kev opened his mouth, and closed it again. "What should I have written, then?"

"The true thing. *If the WAF **were** in blocking mode, it **would** stop this.* That's still imaginary, because it isn't in blocking mode. Or, if you're recommending it: *If we **switch** the WAF to blocking mode, it **will** stop most of these attacks.* That's a real plan, so it's a real conditional."

She turned to Dan's line. "And *if the attacker will put*: no *will* after *if*. Bilal knows why. Week 6."

"The *will* goes in the main part," said Bilal. "Never in the *if* part."

"So?"

Bilal rewrote it:

> *If an attacker **enters** a single quotation mark in the search box, the database **returns** an error. If they **enter** a crafted search, they **can** read every timesheet in the database. This is only possible if they **have** a manager's account.*

"Three sentences, three kinds of *if*," said Marta. "Something that **always** happens, something that **can** happen, and a **limit**. That's a vulnerability, explained."

Dan read it. "That's... exactly what the bug is." He sounded surprised. "I've been trying to say that for twenty minutes."

> **Big question for you:** Kev's sentence was grammatically perfect, and it was still false, because the grammar said something he didn't mean. How often do you think people say things they don't mean, not with their words, but with their grammar? In your first language, how do you show that something is imagined rather than real?

---

## Today's goals

By the end of today, you will be able to:

1. Use the **zero conditional** for things that are always true: how systems and attacks **work**.
2. Use the **first conditional** for **real** future possibilities: plans, risks and warnings.
3. Use the **second conditional** for **imagined** or unlikely situations, and know what it tells the reader.
4. Recognise the **third conditional** (the past that didn't happen), which you'll learn properly in Week 22.
5. Use the other condition words: ***unless, only if, as long as, provided that, in case, even if***.
6. Write **attack conditions** clearly: who, what access, and what must be true.

---

## Part 1: The zero conditional: how things work

**Form:** *If* + **present simple**, **present simple**.
**Meaning:** every time this happens, that happens. A rule, a fact, how a system works.

> *If you **type** the wrong password five times, your account **locks**.*
> *If the disk **is** full, the backup **fails**.*
> *If a user **clicks** "Report Phishing", the email **goes** to the SOC.*
> *If the input **isn't** checked, the database **runs** whatever the attacker sends.*

You can often use ***when*** instead of *if*, with the same meaning: *When the disk is full, the backup fails.*

Zero conditionals are the language of **documentation** and of **explaining a vulnerability**: they describe what the code **does**, every time.

---

## Part 2: The first conditional: real possibilities

**Form:** *If* + **present simple**, ***will*** (or *can, may, might, should, must*) + verb.
**Meaning:** a **real** possibility in the future. It might happen. We're planning for it.

> *If we **deploy** the fix tonight, TimeTrack **will be** safe by morning.*
> *If the attacker **gets** a manager's password, they **can** read every timesheet.*
> *If you **see** anything strange, **call** 4444.* (an instruction in the main part)
> *If the patch **isn't** installed by Friday, we **will** disable the service.*

### The rule you already know (Week 6)

**No *will* in the *if* part.** English uses the **present** after *if*, even when it means the future.

| ❌ | ✅ |
|---|---|
| *If the attacker **will enter** a quote, ...* | *If the attacker **enters** a quote, ...* |
| *If it **will be** exploited, we **will** lose data.* | *If it **is** exploited, we **will** lose data.* |
| *If the vendor **will release** a patch, we **install** it.* | *If the vendor **releases** a patch, we**'ll install** it.* |

(One exception: *if you **will** wait a moment...* is a very polite request. You don't need it.)

### Modals in the main part: how sure are you?

| Main part | Meaning |
|---|---|
| *...they **will** read every timesheet.* | certain |
| *...they **can** read every timesheet.* | it's possible for them |
| *...they **could / might / may** read...* | possible, less sure |
| *...you **should** call 4444.* | advice |
| *...you **must** call 4444.* | a rule |

In security writing, choose carefully. ***can*** is usually right for a vulnerability: it says the attack is **possible**, not that it **will** happen.

---

## Part 3: The second conditional: imagined situations

**Form:** *If* + **past simple**, ***would*** (or *could, might*) + verb.
**Meaning:** an **imagined**, unreal or unlikely situation, **now** or in the future. The past tense doesn't mean the past here. It means **"not real"**.

> *If we **had** MFA on TimeTrack, a stolen password **wouldn't be** enough.* (We **don't** have MFA.)
> *If the WAF **were** in blocking mode, it **would stop** this attack.* (It **isn't**.)
> *If I **were** you, I**'d tell** Priya today.* (advice: I'm not you)
> *If an attacker **got** a manager's password, they **could** read every timesheet.* (possible, but we think it's unlikely)

***were*** for all persons: *If I were, if it were, if the WAF were*. In speech, *if it was* is common too, but write *were*.

### First or second? The grammar tells the reader what you think

The same situation can be first **or** second conditional. The choice tells your reader how **real** you think it is.

| First conditional (real) | Second conditional (imagined / unlikely) |
|---|---|
| *If an attacker **gets** a manager's password, they **can** read all the timesheets.* | *If an attacker **got** a manager's password, they **could** read all the timesheets.* |
| "This is a real risk. Let's plan for it." | "This is unlikely, but here's what could happen." |
| *If we **switch** the WAF to blocking mode, it **will** stop these attacks.* | *If the WAF **were** in blocking mode, it **would** stop these attacks.* |
| a **recommendation**: we can do it | a **description** of how things are **not** |

⚠️ **Kev's mistake:** *If we **had** a WAF* = *we don't have a WAF*. If you **do** have one, that sentence is **false**. Before you write a second conditional, check: **is the *if* part really untrue?**

> 💭 **Pause and think:** Priya once said that she doesn't trust risk reports full of second conditionals: *If an attacker got in, they would... If the server failed, we would...* "It all sounds like a film," she said. "Tell me what **is** true, and what **will** happen if we do nothing." Do you agree? When is it useful to imagine, and when does imagining make a risk feel less real than it is?

---

## Part 4: The third conditional (a first look)

**Form:** *If* + **past perfect**, ***would have*** + past participle.
**Meaning:** the **past**, imagined differently. It didn't happen, and it's too late to change.

> *If we **had found** the bug earlier, we **wouldn't have needed** an emergency fix.*
> *If Owen **had closed** the rule, nobody **would have noticed**.*

You'll study it properly in **Week 22**, with post-incident reviews. For now, two warnings:
1. ❌ *If we **would have** checked...* is a very common mistake. ✅ *If we **had** checked...* (No *would* in the *if* part, again.)
2. Third conditionals can sound like **blame**: *If you had read the email...* In reviews, good teams write about the **process**: *If the review checklist had included firewall rules, the change would have been caught.*

---

## Part 5: Other condition words

| Word | Meaning | Example |
|---|---|---|
| ***unless*** | *if not* | *The bug can't be exploited **unless** the attacker has a manager's account.* |
| ***only if*** | this is the **one** condition | *The attack works **only if** the search box is visible.* |
| ***as long as / provided that*** | if, and only while, this is true | *You can use your own laptop **as long as** it's encrypted.* (*provided that* is more formal) |
| ***in case*** | to be ready for something that **might** happen | *Save your work **in case** the laptop restarts.* (≠ *if*!) |
| ***even if*** | it doesn't change anything | ***Even if** the attacker has the password, MFA stops them.* |
| ***whether (or not)*** | it doesn't matter which | *Report it, **whether or not** you clicked.* |
| ***otherwise*** | if not (a sentence connector) | *Lock your laptop. **Otherwise**, anyone can use your session.* |

**Careful with *unless*:** don't add *not*. ❌ *unless the attacker **doesn't** have an account* (that means the opposite!). ✅ *unless the attacker **has** an account*.

**Careful with *in case*:** *Take a backup **if** the update fails* = take a backup **after** it fails (too late!). *Take a backup **in case** the update fails* = take a backup **before**, to be ready. In security, this difference matters.

**Formal: *Should* at the start.** In advisories and formal letters: ***Should** you notice any unusual activity, please contact us* = *If you notice...* Recognise it; you don't need to use it often.

**Shortened conditions.** Advisories often drop the subject and *be*: ***If exploited**, this vulnerability could allow...* = *If it is exploited...* ***If in doubt**, call 4444.* ***Where possible**, enable MFA.*

---

## Part 6: Conditions in security writing

A vulnerability isn't only *what* goes wrong. It's ***under what conditions***. Readers need to know exactly what must be true for an attack to work, because that tells them their **risk**.

| What to say | Pattern |
|---|---|
| **how the bug works** (zero) | *If the search text **contains** a quotation mark, the query **breaks**.* |
| **what the attacker can do** (first, *can*) | *If an attacker **sends** a crafted search, they **can** read the whole table.* |
| **what the attacker needs** (*only if, unless*) | *This is possible **only if** the attacker has a manager's account.* |
| **what stops it** (*even if, unless*) | ***Even if** the attacker has an account, the WAF in blocking mode would stop most attempts.* |
| **the risk if we do nothing** (first) | *If we **don't fix** it, any stolen manager account **will** expose every timesheet.* |
| **the recommendation** (first) | *If we **deploy** the fix tonight, the risk **will** be gone by Wednesday.* |

Notice how the passive (yesterday) fits in naturally: ***If the input isn't checked**... **If exploited**... **If the account is compromised**...*

### A model explanation

This is the final version of Dan's ticket, after he and Bilal worked on it together. Find the **conditionals** and the **passives**.

> ***TimeTrack: SQL injection in the manager search***
>
> *The search box on the managers' page is vulnerable to SQL injection, because the search text is added directly to the database query. If the text contains a quotation mark, the query breaks and an error is shown. If an attacker sends a crafted search, they can read any data in the TimeTrack database, including every employee's hours and sick days.*
>
> *The page can only be reached from the internal network, and only if the user has a manager's account. However, if a manager's password were stolen, this would give the attacker access to everyone's records. The WAF is in monitor mode, so it records these attacks but doesn't block them.*
>
> ***Fix:** the query has been rewritten with parameters, and will be deployed tonight at 20:00. If the deployment is successful, the issue will be closed on Wednesday morning.*

---

## Summary (read twice)

| Type | Form | Meaning | Example |
|---|---|---|---|
| **zero** | *if* + present, present | always true; how it works | *If the disk is full, the backup fails.* |
| **first** | *if* + present, *will / can / may* + verb | real possibility | *If they get a password, they can read it all.* |
| **second** | *if* + past, *would / could* + verb | imagined / unlikely / not true now | *If we had MFA, it wouldn't work.* |
| **third** | *if* + past perfect, *would have* + p.p. | the past, imagined differently | *If we had found it earlier, we wouldn't have...* |

- **No *will* or *would* in the *if* part.**
- The second conditional says ***the if part is not true***. Check before you use it.
- ***unless*** = if not (no extra *not*); ***only if***; ***as long as / provided that***; ***in case*** (be ready **before**); ***even if***; ***whether or not***; ***otherwise***.
- **Vulnerabilities:** how it works (zero), what the attacker can do (first + *can*), what they need (*only if, unless*), what stops it (*even if*), the risk if we do nothing (first).

---

## Checklist: tick when done

- [ ] Wrote three zero conditionals about how a system I know works.
- [ ] Wrote three first conditionals: a plan, a risk and an instruction.
- [ ] Wrote two second conditionals, and checked that the *if* part is really untrue.
- [ ] Wrote one sentence each with *unless, only if, in case, even if*.
- [ ] Found all the conditionals and passives in the TimeTrack model.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Before every second conditional, ask: "Is that true?"** *If we had a WAF... If MFA were enabled... If users were trained...* Each one tells your reader: **we don't have it**. If you do have it, the sentence is false, and someone will make a decision based on it. When in doubt, describe what **is** (*The WAF is in monitor mode*) and then what **will** happen if something changes (*If we switch it to blocking mode, it will...*). Facts first. Imagination second.

## Study tip

**Read the conditions in advisories.** For the next three advisories you read, find every ***if, unless, only if*** and ***when***. Copy them into your notebook. Then, for each one, write: *Is this condition true for us?* This turns grammar practice into real risk analysis: the conditions are exactly what decides whether you're affected.

---

## Revision questions

1. Zero, first or second? (a) *If the token expires, the user has to log in again.* (b) *If we had more staff, we would monitor 24 hours a day.* (c) *If the vendor releases a patch on Friday, we'll install it on Saturday.*
2. Correct the mistakes. (a) *If the attacker will get in, he will see everything.* (b) *If we would have MFA, this would not happen.* (c) *Unless the user doesn't have admin rights, the attack fails.*
3. Complete with the correct form of the verb in brackets. (a) *If you (click) the link, the malware (run).* (zero) (b) *If we (not / patch) the server tonight, it (be) exposed all weekend.* (first) (c) *If the backup (be) offline, the ransomware (not / reach) it.* (second)
4. *if* or *in case*? (a) *Keep a copy of the config ____ the update breaks something.* (b) *Call the service desk ____ the update breaks something.*
5. Kev writes: *If we had a backup of FS-02, we could restore it.* In fact, Northstar backs up FS-02 every night. Rewrite the sentence so that it's true.
6. Rewrite with *unless*: *If the attacker doesn't have a valid account, they can't exploit the bug.*
7. Write three sentences about any vulnerability you know: how it works (zero), what an attacker can do (first + *can*), and what they need (*only if*).

## Homework

1. **My conditions page.** In your grammar notebook, make a table of the four conditionals with **your own** security example for each. Add *unless, only if, in case, even if* with examples.
2. **Advisory conditions.** Take the Log4Shell description from Week 9. Rewrite it as **three** sentences: how it works (zero), what the attacker can do (first), and what they need (*only if* / *if*).
3. **Say it.** Explain the TimeTrack bug out loud in 45 seconds, as if to Sophie (Head of Development), using at least one zero, one first and one *only if*. Record it.

---

## Connections: how today links to everything else

- **Week 6:** *will* doesn't go after *if* or *when*. The same rule, now in all conditionals.
- **Week 9:** reading CVEs: *allows remote attackers to...* is a hidden conditional (*if an attacker sends..., they can...*).
- **Yesterday:** the passive. *If the input **isn't checked**... **If exploited**...*
- **Tomorrow:** the workshop: cause, condition and effect.
- **Week 17:** security reports. Risk statements are first conditionals: *If we do nothing, ...*
- **Week 22:** the third conditional and blameless reviews.

## End of English, Chapter 52

Kev rewrote his chat message before lunch. He didn't delete the old one. He replied to it, so that everyone could see both.

> *Correction: we DO have a WAF in front of TimeTrack, but it's in monitor mode. If we switch it to blocking mode, it'll stop most of these. Ravi, can we talk about that? (Thanks Marta. Grammar is a security control, apparently.)*

Ravi replied within ten minutes: *Yes. Let's test blocking mode on Thursday.*

The fix was deployed at 20:00. Dan stayed late to watch it. At 20:14, he sent Bilal a screenshot: the search box, with `Owen'` typed in it, and below it, a polite message: *No results found.*

Under the screenshot, Dan had written:

> *If it says "No results found", it works. Zero conditional. Am I doing it right?*

Bilal smiled, and typed back:

> *Perfect. If you write all your tickets like that, Kev will need a new joke.*

Then he added, because it was true:

> *(First conditional. Real possibility.)*

---

## A word for you before you sleep

Today you learned that *if* is not one thing, but four. The tense after *if* is a signal to the reader: **this is always true**, **this could really happen**, **this is imagined**, or **this is a past that didn't happen**. Most people choose by feel, and sometimes their grammar says something they don't mean, like Kev's WAF. You now choose on purpose. In security, where conditions decide whether you're at risk, that's not grammar for its own sake. It's accuracy. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **WAF:** web application firewall. A security system that sits in front of a website and checks the traffic for attacks, such as SQL injection.
- **Monitor mode:** (for a security tool) a setting where the tool **records** attacks but doesn't **block** them. Often used to test a tool before turning it on fully.
- **Parameters:** (here) a safe way to build a database query, where the user's text is sent separately from the SQL code, so it can never be run as code.
- **Ransom note:** a message from kidnappers (or ransomware) demanding money. Kev's joke: Dan's tickets are short, scary and badly written.
