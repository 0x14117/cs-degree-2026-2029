# English Week 11, Day 1: The Passive Voice: *was changed, has been released, must be patched*

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours, one real security advisory (any vendor, any product)

---

## Yesterday, today, tomorrow

- **Last week:** **joining ideas**: the seven jobs of linking words, their three types and punctuation, relative clauses (*which, that, who, whose, where*), the comma that changes everything, and commands inside sentences. Bilal turned fourteen notes into an explanation for 520 people, and Dr Okafor told him: *"I can see that you understand. Show me."*
- **Today:** **the passive voice**: *The rule **was added**. The patch **has been released**. Passwords **must be changed**.* How to make it in every tense, when it's the best choice, and when it hides something that the reader needs to know.
- **Tomorrow:** **conditionals**: *If the input **isn't** checked, an attacker **can**... If we **had** MFA, this **wouldn't** happen.* How to talk about conditions, real and imagined.

## Our story: Whose account? (English, Chapter 51)

On Thursday morning, Kev found it during his weekly firewall review: a new rule on FW-01, number 214, that allowed Remote Desktop (port 3389) from **anywhere on the internet** to a server in the data room.

"That shouldn't exist," he said. "Nobody opens RDP to the internet. Not in 2026." He was already closing it. "Write it up, Bilal. Quick note for Priya. Who, what, when."

The change log was clear about **what** and **when**. It also showed **which account** had made the change: `adm-rpatel`. Ravi Patel's admin account. Ravi, the IT Infrastructure manager.

Bilal wrote:

> *Ravi Patel opened port 3389 to the internet on FW-01 on 31 March at 16:40. Kev closed it this morning at 09:12.*

He read it. Short, clear, active. Who, what, when. He was about to send it when Marta, who was reading over his shoulder with a coffee, said: "Do you know that?"

"It's in the log. His account."

"His **account** did it. Do you know that **Ravi** did it?"

Bilal looked at the log again. *adm-rpatel.* An account is not a person. An account is a username and a password, and passwords can be shared, stolen or left logged in.

"No," he said slowly. "I know his account did it."

"Then write what you know." She put her coffee down. "Your sentence is active. Active is usually better: it's clear, it says who did what. But **this** active sentence puts a name on something you haven't proved. If Ravi didn't do it, you've just told the Head of Security that he did, in writing."

Bilal rewrote it:

> *Rule 214 **was added** to FW-01 on 31 March at 16:40, using the `adm-rpatel` account. It allowed RDP (port 3389) from any internet address to SRV-DR-04. The rule **was removed** by Kev at 09:12 today. We are checking who made the change, and whether the server **was accessed**.*

"Better," said Marta. "Now the passive is doing an honest job. You don't know the doer, so you don't name one."

At 11:30, the answer came from Ravi himself, red in the face, at the SOC door. A new engineer in his team, Owen, had been helping a supplier connect for remote support on Tuesday afternoon. Ravi had left his admin session open on his laptop during a meeting. Owen had used it, *"just for ten minutes"*, opened the rule, and forgotten to close it.

"I've already spoken to him," said Ravi. "And to myself. It won't happen again." He looked at Bilal. "Thanks for not writing *Ravi opened the port*. Kev told me you nearly did."

Kev, at the next desk, did not look up.

That afternoon, a different email arrived. A cleaning company that Northstar used, Brightfield Facilities, had had a "security incident". Its statement was four sentences long:

> *We recently became aware of unusual activity on one of our systems. Some customer information may have been accessed. Mistakes were made, and lessons have been learned. Appropriate steps are being taken.*

Marta read it out loud, and then laughed, a short, unhappy laugh.

"Four sentences," she said. "Four passives. And not one person in any of them. **Who** accessed the information? **Who** made the mistakes? **What** steps? **Taken by whom?**" She looked at Bilal. "This morning, you used the passive because you didn't know. They used it because they **do** know, and they don't want to say."

> **Big question for you:** The same grammar can be honest (*I don't know who did it, so I won't guess*) or dishonest (*I know who did it, and I won't tell you*). Is grammar ever **neutral**? When you read a sentence like *Mistakes were made*, what questions should you ask? And when you write, how can a reader tell which kind of passive you're using?

---

## Today's goals

By the end of today, you will be able to:

1. Make the passive in **every tense** you know: *is checked, is being checked, was checked, has been checked, will be checked, must be checked*.
2. Turn active sentences into passive ones, and passive into active.
3. Decide when to include the **agent**[N1] (*by Kev*) and when to leave it out.
4. Choose **active or passive** for a reason: what's known, what's important, and who needs to act.
5. Recognise the passive that **hides responsibility**, and ask the right question back.
6. Avoid the common mistakes: ~~*was happened*~~, ~~*the data encrypted*~~, ~~*was stole*~~.

---

## Part 1: What the passive is

In an **active** sentence, the subject **does** the action. In a **passive** sentence, the subject **receives** the action. The thing that was the **object** moves to the front.

| | Subject | Verb | Object / agent |
|---|---|---|---|
| **Active** | *Kev* | *removed* | *the rule.* |
| **Passive** | *The rule* | *was removed* | *(by Kev).* |

**The passive = *be* + past participle**[N2]. The verb *be* shows the **tense**. The past participle (*removed, encrypted, stolen, sent*) shows the **action**, and it never changes.

> *The rule **was removed**.* (past)
> *The rule **has been removed**.* (present perfect)
> *The rule **will be removed**.* (future)

Only verbs that **have an object** can be passive. *Kev removed the rule* → *The rule was removed*. ✅ But *The incident happened* has no object, so ❌ *The incident was happened* is impossible. (More in Part 5.)

---

## Part 2: The passive in every tense

You already know these tenses (Weeks 3 to 6). The passive just adds ***be*** in the right form.

| Tense | Active | Passive |
|---|---|---|
| **present simple** | *The SIEM **collects** the logs.* | *The logs **are collected** (by the SIEM).* |
| **present continuous** | *Someone **is scanning** the network.* | *The network **is being scanned**.* |
| **past simple** | *The attacker **stole** 400 passwords.* | *400 passwords **were stolen**.* |
| **past continuous** | *IT **was updating** the server.* | *The server **was being updated**.* |
| **present perfect** | *The vendor **has released** a patch.* | *A patch **has been released**.* |
| **past perfect** | *Someone **had disabled** the alert.* | *The alert **had been disabled**.* |
| **future (*will*)** | *We **will reset** all passwords.* | *All passwords **will be reset**.* |
| ***going to*** | *IT **is going to replace** the laptops.* | *The laptops **are going to be replaced**.* |
| **modal verbs** | *You **must patch** the server.* | *The server **must be patched**.* |
| | *Attackers **can exploit** this bug.* | *This bug **can be exploited**.* |
| | *We **should enable** MFA.* | *MFA **should be enabled**.* |

**Negatives and questions** work the same way as the tense, using *be* (or the first helping verb):

> *The data **wasn't encrypted**.* / ***Was** the data **encrypted**?*
> *The patch **hasn't been installed** yet.* / ***Has** the patch **been installed**?*
> *This bug **can't be exploited** remotely.* / ***Can** it **be exploited** remotely?*

**Irregular past participles that security writers use every day.** Learn the third column.

| verb | past simple | **past participle** |
|---|---|---|
| steal | stole | **stolen** |
| write | wrote | **written** |
| send | sent | **sent** |
| find | found | **found** |
| take | took | **taken** |
| break | broke | **broken** |
| hide | hid | **hidden** |
| give | gave | **given** |
| choose | chose | **chosen** |
| know | knew | **known** |
| run | ran | **run** |
| set | set | **set** |
| leak | leaked | **leaked** |

> 💭 **Pause and think:** Urdu has a passive too (*kiya gaya*, *chori ho gaya*), but in everyday Urdu, people often say *the phone got stolen* in a way that feels like it **happened by itself**: *mera phone chori ho gaya*. English has that feeling too, in the informal ***get*-passive**: *My phone **got stolen**. The server **got hacked**.* It's fine in speech and chat. In a report, use *be*: *The laptop **was stolen**.* Notice how often, in any language, we describe bad things as if nobody did them. Why might that be?

---

## Part 3: The agent: *by* + who did it

The **agent** is the person or thing that did the action. In a passive sentence, you **can** add it with ***by***, but most of the time, you **don't**.

**Leave the agent out when:**

| Reason | Example |
|---|---|
| You **don't know** who did it. | *Rule 214 **was added** on 31 March.* |
| It's **obvious**. | *The attacker **was blocked**.* (by our firewall, obviously) |
| It's **not important**. | *The logs **are stored** for 90 days.* (who stores them doesn't matter) |
| It's **"people in general"**. | *English **is spoken** here.* |

**Put the agent in when** it's **new** or **important** information. It goes at the **end**, where English puts the important news (Week 2):

> *The vulnerability **was discovered by a student** in Brazil.* (the surprising part)
> *The rule was removed **by Kev** at 09:12.* (it matters who closed it, for the record)

⚠️ Don't add *by someone*, *by people* or *by them*: ❌ *The server was hacked by someone.* If you don't know, just stop: *The server was hacked.*

---

## Part 4: Active or passive? Choose for a reason

The passive isn't "better" or "more formal". It's a tool that moves the **focus**. In English, the start of a sentence is the **topic**: what we're talking about. So choose the voice that puts the **right thing first**.

### Use the passive when the thing matters more than the doer

Security writing is full of passives, because it's usually about **systems, data and events**:

> *All laptops **are encrypted** with BitLocker.* (describing a system)
> *The email **was delivered** to 43 mailboxes at 10:12.* (a timeline: the email is the topic)
> *CVE-2021-44228 **was published** in December 2021.* (a fact about the CVE)
> *Versions 4.0 through 4.3.1 **are affected**. The issue **has been fixed** in 4.3.2.* (an advisory)

### Use the active when the reader needs to know **who**

1. **Instructions and recommendations: who must act?**

| Passive (unclear) | Active (clear) |
|---|---|
| *Passwords should be changed.* | ***All staff** must change their passwords by Friday.* |
| *The server must be patched.* | ***Ravi's team** will patch the server tonight.* |
| *It is recommended that MFA be enabled.* | ***We recommend** enabling MFA.* / ***Please** enable MFA.* |

A recommendation in the passive is a recommendation that **nobody owns**. In a report, every action needs an **owner** (Week 17).

2. **When the actor is known and relevant.** *The link **was clicked*** is correct, but it hides the most useful fact: **who** clicked it, so you can help them. *Tom clicked the link* is clearer, and kinder than it sounds, if the next sentence is *He reported it within a minute*.

3. **When it's simply clearer.** *The ticket was closed by Kev after the logs had been checked by Jess* → *Jess checked the logs, and then Kev closed the ticket.* Too many passives make writing slow and heavy.

### The two kinds of passive

| The **honest** passive | The **evasive**[N3] passive |
|---|---|
| *Rule 214 **was added** using the `adm-rpatel` account. We are checking who made the change.* | *Mistakes **were made**.* |
| The writer **doesn't know**, and **says** they don't know. | The writer **knows**, and doesn't say. |
| Facts are clear: what, when, which system. | Facts are missing: what, who, how many, which steps. |

When you **read** an evasive passive, ask the missing questions: ***By whom? What exactly? How many? When?*** When you **write**, ask yourself: *Am I leaving out the agent because I don't know it, or because I don't want to say it?*

### The passive and blame

There's one more honest use, which you'll study in **Week 22**: **blameless**[N4] post-incident reviews. Good security teams write *The rule was left open* rather than *Owen left the rule open*, not to hide the truth (everybody involved knows), but because the review is about **the process** that allowed it, not about punishing one person. Blaming people makes them hide mistakes next time. In Northstar's review of rule 214, the most important sentence was: *Admin sessions **can be used** by anyone with access to an unlocked laptop.* That's a fact about the **system**, and it can be fixed.

---

## Part 5: The common mistakes

| ❌ | ✅ | Why |
|---|---|---|
| *The incident **was happened** at 10:00.* | *The incident **happened** at 10:00.* | *happen, occur, arrive, appear, exist, fail (alone), die* have no object, so they **can't** be passive. |
| *An error **was occurred**.* | *An error **occurred**.* | Same. |
| *The data **encrypted** by the ransomware.* | *The data **was encrypted** by the ransomware.* | No *be* = no passive. (The sentence now says the data encrypted something!) |
| *400 passwords **were stole**.* | *...were **stolen**.* | The passive needs the **past participle**, not the past simple. |
| *The patch **has released**.* | *The patch **has been released**.* | The patch didn't release anything: it **was** released. |
| *The server **is consisted** of three parts.* | *The server **consists** of three parts.* | *consist, belong, contain* aren't passive. |
| *The attack **was being started** at 02:10.* | *The attack **started** at 02:10.* | *start* can be active without an object. Don't make it passive unless someone started it. |
| *It **was** happened by mistake.* | *It **happened** by mistake.* / *It **was done** by mistake.* | Choose: *happen* (no passive) or *do* (passive OK). |

**Quick test:** can you add *by someone*? *The rule was added (by someone)* ✅. *The incident was happened (by someone)* ❌. If *by someone* sounds impossible, the verb can't be passive.

**Watch out for *is located, is based, is used, is required*.** These are passive, and they're very common and correct: *The server **is located** in the data room. Northstar **is based** in Liverpool. MFA **is required** for all admin accounts.*

---

## Part 6: The passive in security writing

### Advisories and CVEs (read)

You've already read these in Week 9. Now you can see the grammar:

> *A vulnerability **has been identified** in Ferrowave MFT. Versions 4.0 through 4.3.1 **are affected**. The issue **has been resolved** in version 4.3.2. Exploitation **has been observed** in the wild.*

Advisories use the passive because the **product** is the topic, and because the vendor often doesn't want to say who found the bug, or who wrote it.

### Timelines (write)

From Week 4: *10:12 The email **was delivered** to 43 mailboxes. 10:14 The first link **was clicked**. 10:31 The sender's domain **was blocked**.* Passive lines keep the **event** as the topic. Mix them with active lines when the actor matters: *10:31 Kev blocked the sender's domain.*

### Impersonal passives: *It is believed that...*

Formal reports sometimes use *It + passive + that*:

> ***It is believed that** the attacker entered through the VPN.*
> ***It has been confirmed that** no customer data was accessed.*
> ***It is recommended that** all admin sessions time out after 10 minutes.*

These sound formal and careful. Use them **sparingly**: *It is believed* by whom? Usually, *We believe...* is clearer and more honest. Keep *It has been confirmed that...* for when the confirmation is real, and say how it was confirmed.

### A model paragraph

This is from the final note on rule 214, written by Bilal and approved by Priya. Find the six passives, and say why each one is passive.

> *On 31 March at 16:40, rule 214 **was added** to FW-01, using Ravi Patel's admin account. The change **was made** by a new engineer, who had used Ravi's open session to give a supplier temporary access. The rule allowed RDP from any internet address to SRV-DR-04, and it **was not removed** after the work. Kev found it during his weekly review and removed it at 09:12 on 2 April. The server's logs show no logins from outside the company, so we believe it **was not accessed**. However, admin sessions **can be used** by anyone with access to an unlocked laptop. We recommend that admin sessions **are locked** automatically after five minutes.*

---

## Summary (read twice)

- **Passive = *be* + past participle.** *be* shows the tense: *is checked, is being checked, was checked, has been checked, will be checked, must be checked*.
- Only verbs with an **object** can be passive. ❌ *was happened, was occurred, is consisted*.
- **Agent** (*by Kev*): leave it out if unknown, obvious or unimportant; put it at the end if it's new or important. Never *by someone*.
- **Passive** when the **thing** is the topic: systems, data, events, advisories, timelines.
- **Active** when the reader needs to know **who**: instructions, recommendations, owners of actions.
- **Honest passive:** I don't know, and I say so. **Evasive passive:** I know, and I hide it (*Mistakes were made*). Ask: ***By whom? What exactly?***
- *get*-passive (*got hacked*) for speech; *be*-passive for writing.

---

## Checklist: tick when done

- [ ] Wrote the passive of one sentence in all eleven tenses and forms in Part 2.
- [ ] Learned the 13 irregular past participles, and tested myself.
- [ ] Found the six passives in the model paragraph, and wrote why each one is passive.
- [ ] Found five passives in a real advisory, and decided: honest or evasive?
- [ ] Rewrote three passive recommendations as active ones, with an owner.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write what you know, not what you guess.** In incident work, you often know **what** happened before you know **who** did it. The passive lets you write the facts **now**, without inventing a doer: *The file was copied at 02:14 using the svc-backup2 account.* When you find out who, you change it to active. Never let a short, confident active sentence say more than your evidence does. It feels clearer, but if it's wrong, it's the most dangerous sentence in the report.

## Study tip

**Collect evasive passives.** For one week, when you read company statements about data breaches (search for *"statement" "data breach"* in the news), copy any passive that hides something into your notebook. Next to each one, write the question it doesn't answer. Then rewrite it as an honest active sentence (invent the details). You'll start to hear these sentences everywhere: in politics, in apologies, in your own excuses.

---

## Revision questions

1. Make these passive. Leave out the agent if it isn't needed. (a) *Someone deleted the logs.* (b) *The vendor has released a patch.* (c) *We will reset all passwords tonight.* (d) *Attackers are scanning our network.* (e) *You must not share passwords.*
2. Make these active. Invent a sensible agent if you need one. (a) *The phishing email was reported by Graham.* (b) *The server has been patched.* (c) *MFA should be enabled for all accounts.*
3. Correct the mistakes. (a) *The breach was happened last week.* (b) *The data encrypted by the attacker.* (c) *The laptop was stole from a car.* (d) *A new version has released.*
4. Write the past participle: *steal, write, hide, choose, run, set, break, find*.
5. Active or passive? Choose, and say why. (a) a recommendation in a report that someone must act on (b) a line in a timeline about an email (c) a sentence in an advisory about which versions are affected
6. Ask three questions about this statement: *Some systems were affected, and data may have been accessed.*
7. Rewrite Bilal's first sentence (*Ravi Patel opened port 3389...*) honestly, using the passive, as he did.

## Homework

1. **Advisory hunt.** Take a real advisory (NCSC, CISA, Microsoft, any vendor). Underline every passive. Count them. For each one, could you add *by + agent*? Would it help?
2. **Two versions.** Write a five-line timeline of any incident from this course, first with all passive lines, then mixing active and passive. Which one is clearer? Why?
3. **Say it.** Explain out loud, in 45 seconds, the difference between an honest and an evasive passive, with one example of each. Record it.

---

## Connections: how today links to everything else

- **Week 4:** timelines. Passive lines are another way to write them: *The email was delivered at 10:12.*
- **Week 5:** the present perfect. *has been released, has been found, have been encrypted* are present perfect passives.
- **Week 6:** modal verbs. *must be patched, should be enabled, can be exploited*.
- **Week 9:** advisories and CVEs: full of passives. Now you know why.
- **Tomorrow:** conditionals. *If the input **is not checked**, an attacker can...* The passive and conditionals often work together.
- **Week 17:** security reports. Every recommendation needs an owner: active voice.
- **Week 22:** blameless post-incident reviews: the passive, used kindly and honestly.

## End of English, Chapter 51

At five o'clock, Bilal sent Brightfield's statement back to Marta, with his own version underneath. He'd written it as a game, the way Ayesha would: *What would they say if they had to be honest?*

> *On 28 March, an attacker logged in to our booking system with a staff member's password, which had been stolen in a phishing email. They downloaded the names, addresses and phone numbers of about 2,000 customers. We didn't have MFA on that system. We have now turned it on, reset all staff passwords, and reported the incident to the ICO.*

The details were invented. But every sentence had a person in it, and every sentence answered a question.

Marta replied in two minutes.

> *Yes. That's what a statement looks like when someone is brave. You'll write one like that for real one day, and you'll be scared, and you'll write it anyway. M.*

He thought about Ravi at the SOC door, red in the face, saying *And to myself*. That had been brave too. Ravi could have let Bilal's careful passive sentence protect him. Instead, he'd come and added the agent himself.

Bilal opened his notebook and wrote, under the date:

> ***Passive = I don't know who. Not: I won't tell you who.***

---

## A word for you before you sleep

Today you learned a piece of grammar that is easy to build (*be* + past participle) and hard to use well. The form takes ten minutes. The judgement takes years: knowing when the thing matters more than the person, when the person must be named, and when a sentence with nobody in it is protecting the truth or hiding it. You'll read thousands of passives in your career, in advisories, reports and statements. From today, you'll notice which kind they are. Tomorrow: *if*.

---

## Notes (hard words explained)

- **[N1] Agent:** in grammar, the person or thing that **does** the action in a passive sentence, introduced with *by*: *The rule was removed **by Kev***. (In security, an "agent" is also a small program installed on a computer, like an EDR agent. Different meaning, same word.)
- **[N2] Past participle:** the third form of a verb: *removed, stolen, written, sent*. You met it in Week 5 (the present perfect). It's used in the present perfect and in the passive.
- **[N3] Evasive:** avoiding a clear answer, often on purpose. *An evasive reply* doesn't answer the question that was asked.
- **[N4] Blameless:** (here) a way of reviewing an incident that looks for problems in **systems and processes**, not for a person to punish. You'll learn about blameless reviews in Week 22.
- **ICO:** the Information Commissioner's Office, the UK organisation that companies must tell about serious personal data breaches.
