# English Week 3, Day 2: The Present Continuous: What Is Happening Now

**Type:** Lecture
**Time:** about 1 hour 10 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** the **present simple**: facts, routines and **how systems work**. *The SIEM **collects** logs.* The famous **-s**. Describing a process with *First, Then, If, Finally*. HR wanted to share Bilal's "How the SOC works".
- **Today:** the **present continuous**: *Someone **is scanning** our network.* What is happening **now**, temporary situations, and changes. How to choose between the two present tenses. And **state verbs**: verbs that (almost) never take *-ing*.
- **Tomorrow:** the workshop. You'll explain how your home network works.

## Our story: Live (English, Chapter 12)

Thursday, 14:20. Kev was back from leave, and he was standing up, which Kev never did.

"Lads, lads, look at this." He pointed at the big screen. A line on the graph was climbing fast. "Someone's hammering the VPN. Failed logins. Hundreds a minute."

Everyone in the SOC turned to look. Marta was already typing.

"Bilal," she said, without looking up. "You're on comms[N1]. Post updates in the incident channel every ten minutes. Priya and IT are reading it. Short. Clear. What is happening now."

Bilal's heart jumped. He opened the incident channel on Teams. Twenty people were in it. Priya. The Head of IT. People he'd never met.

He wrote his first update.

> *14:22 — An attacker tries to log in to the VPN. He tries many passwords. We are knowing the IP addresses. Marta checks the firewall.*

He read it. Something was wrong, but he didn't know what. There was no time. He posted it.

Ten minutes later:

> *14:32 — The attack continues. The attacker uses 40 IP addresses now. The failed logins increase. Kev blocks the IPs. No account is compromise.*

At 14:40, the graph started to fall. Kev had blocked the IP ranges at the firewall. The attack was over: hundreds of attempts, zero successful logins.

At 15:00, Marta read the incident channel from the top. Then she turned her chair to face Bilal.

"You did well," she said. "Every ten minutes, like I asked. Short, clear, facts. Priya said thank you." She paused. "But read your first update again. *An attacker tries to log in.* What does that sound like?"

Bilal read it. *An attacker tries to log in to the VPN.*

"Like... something that happens every day?"

"Like a description in a textbook. *A cat eats fish. An attacker tries to log in.*" She smiled. "In an incident, you need the tense that says: **right now, while you read this, it is happening.**"

> **Big question for you:** In an incident, "now" changes every minute. The update you wrote at 14:22 is old news by 14:30. How do you describe something that is still moving, still changing, while you write about it? And is there anything in your own life that you can only describe as "happening", not as "being"?

---

## Today's goals

By the end of today, you will be able to:

1. Make the **present continuous**: *am / is / are + -ing*, with correct spelling.
2. Use it for things happening **now**, **temporary** situations and **changes**.
3. Choose between the **present simple** and the **present continuous**.
4. Use **state verbs** (*know, need, contain, belong...*) without *-ing*.
5. Write **live updates** during an incident.

---

## Part 1: How to make it

The **present continuous**[N2] = ***am / is / are*** + **verb-*ing***.

| | Positive | Negative | Question |
|---|---|---|---|
| *I* | *I **am** (I'm) scann**ing**.* | *I'm **not** scanning.* | ***Am** I scanning?* |
| *he / she / it* | *It **is** (it's) scann**ing**.* | *It **isn't** scanning.* | ***Is** it scanning?* |
| *you / we / they* | *They **are** (they're) scann**ing**.* | *They **aren't** scanning.* | ***Are** they scanning?* |

**Both parts are needed.** ❌ *The attacker trying.* (no *is*) ❌ *The attacker is try.* (no *-ing*) ✅ *The attacker **is trying**.*

### Spelling the -ing

| Verb | Rule | Examples |
|---|---|---|
| most verbs | add **-ing** | *block → blocking, check → checking, send → sending* |
| ends in **-e** | drop the **e**, add **-ing** | *make → making, use → using, update → updating, write → writing* |
| short verb: consonant + vowel + consonant, stress at the end | **double** the last letter | *scan → scanning, run → running, stop → stopping, log → logging, drop → dropping, permit → permitting* |
| ends in **-ie** | **-ie → -ying** | *lie → lying, die → dying* |
| ends in **-y** | just add **-ing** | *try → trying, deploy → deploying, copy → copying* |

(*Open → opening* and *visit → visiting* don't double: the stress is at the **start**, *O-pen, VI-sit*.)

---

## Part 2: When do we use it?

| Use | Examples |
|---|---|
| **Now**: happening at this moment, while you speak or write | *Someone **is scanning** our network. Kev **is blocking** the IPs. The backup **is running**.* |
| **Temporary**[N3]: true for now, but not forever | *I'**m working** nights this week. We'**re using** the old VPN until Friday. Marta **is leading** the incident.* |
| **Changes and trends**: something getting bigger, smaller, better, worse | *Phishing attacks **are increasing**. The graph **is falling**. My English **is improving**.* |
| **Annoying habits**, with *always* (informal) | *Kev **is always talking** about football!* |

(There's one more use, for **future plans**: *I'**m meeting** Priya tomorrow.* You'll learn it in Week 6.)

### Time words for "now" and "temporary"

| Now | Temporary |
|---|---|
| *now, right now, at the moment, currently, still* | *today, this week, this month, these days, for now, until Friday* |

***Currently*** is very common in professional writing: *We are **currently** investigating the issue.* It goes before the *-ing* verb, or at the start.

---

## Part 3: Present simple or present continuous?

This is the big question of this week. Here's the key:

| Present simple | Present continuous |
|---|---|
| **always, usually, in general** | **now, at the moment, for now** |
| a **permanent** fact or routine | a **temporary** action or situation |
| *The server **runs** Linux.* (that's what it is) | *The server **is running** a backup.* (right now) |
| *Kev **works** in the SOC.* (his job) | *Kev **is working** from home today.* (just today) |
| *I **use** Kali for testing.* (my habit) | *I'**m using** Parrot OS this month, to try it.* (temporary) |
| *Attackers **use** phishing to steal passwords.* (general fact) | *Attackers **are using** a new phishing kit this week.* (a current trend) |
| *The SIEM **sends** an alert when it **finds** something.* (how it works) | *The SIEM **is sending** hundreds of alerts!* (look, now!) |

### One sentence, two tenses

You can use both in one sentence. It's very common:

- *The firewall usually **blocks** this traffic, but right now it **is allowing** it.* (normal behaviour vs. what's happening now: that's a sign of a problem!)
- *Marta normally **works** on Mondays, but this week she'**s working** on Tuesday.*

> 💭 **Pause and think:** Look at the first example. In security, the most interesting things often happen exactly here: when what a system **is doing** is different from what it **usually does**. Anomaly detection[N4] is just this sentence, done by a computer: *It usually does X. Right now, it is doing Y.*

---

## Part 4: State verbs (no -ing!)

Some verbs describe a **state**[N5], not an action: what you think, know, feel, have or are. A state is not "happening"; it just **is**. These verbs usually **don't** take *-ing*, even when you mean "now".

| Group | Verbs |
|---|---|
| **Thinking and knowing** | *know, understand, believe, think* (= opinion), *remember, forget, mean, realise, recognise, doubt* |
| **Wanting and liking** | *want, need, prefer, like, love, hate, wish* |
| **Having and being** | *have* (= own), *own, belong (to), contain, include, consist (of), exist, depend (on), cost, weigh* |
| **Senses and seeming** | *seem, appear, look* (= seem), *sound, smell, taste, hear, see* |

| ❌ Common mistake | ✅ Correct |
|---|---|
| *I **am knowing** the IP addresses.* | *I **know** the IP addresses.* |
| *The file **is containing** malware.* | *The file **contains** malware.* |
| *I **am having** a ThinkPad.* | *I **have** a ThinkPad.* |
| *This laptop **is belonging** to Sarah.* | *This laptop **belongs** to Sarah.* |
| *We **are needing** more time.* | *We **need** more time.* |
| *I **am understanding** now.* | *I **understand** now.* |
| *It **is depending** on the config.* | *It **depends** on the config.* |
| *What **are you meaning**?* | *What **do you mean**?* |

These mistakes are **very** common in South Asian English. Native speakers notice them at once.

### Verbs with two meanings

A few verbs can be a **state** (no *-ing*) or an **action** (*-ing* is fine), with different meanings:

| Verb | State (no -ing) | Action (-ing OK) |
|---|---|---|
| ***think*** | *I **think** it's a false positive.* (= my opinion) | *I'**m thinking** about the problem.* (= using my brain now) |
| ***have*** | *I **have** two monitors.* (= own) | *I'**m having** lunch. We'**re having** a meeting. We'**re having** problems with the VPN.* (= an activity, an experience) |
| ***see*** | *I **see** the problem.* (= understand / notice) | *I'**m seeing** a lot of alerts.* (= experiencing, in tech talk) / *I'**m seeing** Priya at 3.* (= meeting) |
| ***look*** | *It **looks** suspicious.* (= seems) | *I'**m looking** at the logs.* (= action) |

---

## Part 5: Live updates during an incident

During an incident, people need updates that answer: **What is happening now? What are we doing? What is the impact? When is the next update?**

The present continuous is the main tense, with **state verbs** in the present simple, and **times** at the start.

### A good live update

> ***14:22** — We **are seeing** a large number of failed logins to the VPN. The attempts **are coming** from about 15 IP addresses. No logins **have succeeded** so far*[^1]*. We **are blocking** the IPs at the firewall now. Next update at 14:35.*

> ***14:35** — The attack **is continuing**, but the number of attempts **is falling**. The attacker **is now using** about 40 IP addresses. We **know** the IP ranges, and Kev **is blocking** them. There **is** still no sign of a successful login. Next update at 14:50.*

> ***14:50** — The attack **has stopped**. We **are monitoring** the VPN closely. We **are also checking** if any of the targeted accounts **need** a password reset. Next update at 16:00, or earlier if anything changes.*

[^1]: ***have succeeded*** and ***has stopped*** are the **present perfect**. You'll learn this tense in Week 5. For now, just copy the phrases.

### Useful phrases for live updates

| Phrase | Use |
|---|---|
| *We **are currently investigating**...* | starting the update |
| *We **are seeing**...* | what you observe |
| *The attacker **is trying** to...* | what the attacker is doing |
| *The number of... **is increasing / falling**.* | trends |
| *We **are working on**...* | what the team is doing |
| *We **don't** yet **know**...* | what you don't know (state verb!) |
| *There **is** no sign of...* | important negative facts |
| *Next update at...* | always end with this |

> 💭 **Pause and think:** Why does every update end with *Next update at...*? Imagine you're Priya, in a meeting, waiting for news. What do you do if you don't know when the next update is coming? You keep checking your phone, or you start calling people. One small sentence saves everyone's time, and calms everyone down.

---

## Part 6: Common mistakes

| Mistake | ❌ | ✅ |
|---|---|---|
| Missing *be* | *The attacker trying many passwords.* | *The attacker **is** trying...* |
| Missing *-ing* | *Kev is block the IPs.* | *Kev is **blocking**...* |
| Present simple for "now" | *Look! An attacker tries to log in.* | *Look! An attacker **is trying**...* |
| Continuous for routines | *Every night, the backup is running.* | *Every night, the backup **runs**.* |
| State verb with -ing | *We are knowing the IPs.* | *We **know** the IPs.* |
| Spelling | *scaning, loging, makeing* | *scanning, logging, making* |

---

## Summary (read twice)

- **Present continuous:** ***am / is / are* + verb-*ing***. Both parts needed.
- **Spelling:** *make → making*; *scan → scanning* (double); *lie → lying*; *try → trying*.
- **Use it for:** **now** (*Someone is scanning*), **temporary** (*I'm working nights this week*), **changes** (*Attacks are increasing*).
- **Simple vs continuous:** **always/in general** → simple (*The server runs Linux*). **Now/for now** → continuous (*The server is running a backup*).
- **State verbs** don't take *-ing*: *know, understand, want, need, have (own), belong, contain, include, depend, mean, seem*. ❌ *I am knowing.* ✅ *I know.*
- **Two meanings:** *I think* (opinion) / *I'm thinking* (using my brain); *I have* (own) / *I'm having lunch* (activity).
- **Live updates:** time + what's happening (continuous) + what we know (simple) + impact + *Next update at...*

---

## Checklist: tick when done

- [ ] Wrote the spelling table, with three examples of my own for each row.
- [ ] Wrote five sentences about what is happening **now**, around me.
- [ ] Wrote five pairs of sentences: one present simple, one present continuous, with the same verb.
- [ ] Fixed the eight state-verb mistakes in Part 4, without looking.
- [ ] Copied the three live updates, and underlined every verb (simple and continuous in different colours).
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Narrate[N6] what you do.** When you work on your computer, practise describing what you're doing, out loud, in English, like a live update: *I'm opening Wireshark. I'm filtering for DNS. I'm looking at the third packet. It seems strange.* It feels silly. It works. It's also exactly what you'll do in pair work, interviews (technical tasks) and incident calls.

## Study tip

**Watch a live stream.** Find a live stream or recorded video of someone doing a CTF, a malware analysis or a coding session, and **talking** while they do it. Listen for the present continuous: *I'm trying..., It's sending..., We're looking for...* Write down five phrases you hear.

---

## Revision questions

1. Write the *-ing* form: (a) *scan* (b) *make* (c) *log* (d) *try* (e) *lie* (f) *open* (g) *write* (h) *stop*
2. Present simple or continuous? Choose. (a) *The SIEM (collects / is collecting) logs from every server.* (b) *Look at the graph! The traffic (increases / is increasing) very fast.* (c) *Marta (works / is working) from home today.* (d) *Kev usually (talks / is talking) very fast.*
3. Correct the mistakes: (a) *I am knowing the answer.* (b) *The attacker trying to log in.* (c) *This file is containing a virus.* (d) *The admin is block the account.*
4. Complete with the verb in brackets, simple or continuous: (a) *Right now, we ____ (investigate) the alert.* (b) *The firewall ____ (block) port 23 by default.* (c) *I ____ (think) it's a false positive.* (d) *We ____ (have) a problem with the VPN at the moment.*
5. Write one sentence with **both** tenses about a server that usually does one thing, but right now is doing something else.
6. Make it negative, then make it a question: *The script is running.*
7. Write a short live update (3 or 4 sentences) about this: *It's 10:05. A user reported a phishing email. You are checking who else got it. So far, 12 people got it. You don't know yet if anyone clicked.*

## Homework

1. **Write a live update series.** Imagine a small incident (a website is down, a laptop has malware, a lot of spam is coming in). Write **three** updates, ten minutes apart, like the examples in Part 5. Use the present continuous, state verbs correctly, and end each with *Next update at...*.
2. **Narrate for five minutes.** Do something on your computer (a TryHackMe room, a Python exercise, setting up a VM), and describe it out loud, in English, as you do it. Record it. Listen for missing *is/are* and missing *-ing*.
3. **State verb hunt.** Find five state verbs in an article or video this week. Write each one in a sentence in your notebook.

---

## Connections: how today links to everything else

- **Day 1:** present simple for how things **work**. Today: continuous for what's **happening**. Together, they describe almost any system: normal behaviour and current behaviour.
- **Week 4:** the past continuous: *While the backup **was running**, the server **crashed**.* Same shape (*was/were + -ing*), in the past.
- **Week 5:** the present perfect, for *has stopped, have succeeded*: you saw them in the live updates.
- **Week 13:** messages during an incident: tone, escalation, and short messages under pressure.
- **Week 19:** in meetings, people narrate their work: *I'm currently working on the firewall migration.*

## End of English, Chapter 12

That evening, Bilal rewrote his two updates, just for himself, in his notebook:

> *14:22 — We **are seeing** many failed logins to the VPN. Someone **is trying** a lot of different passwords. We **know** the IP addresses. Marta **is checking** the firewall. Next update at 14:35.*

> *14:32 — The attack **is continuing**. The attacker **is now using** 40 IP addresses, and the number of failed logins **is increasing**. Kev **is blocking** the IPs. No account **is compromised**. Next update at 14:45.*

He compared them with what he'd posted. Six changes. *We are knowing* had been the worst. He wrote it on his "My mistakes" page, in red, with three stars.

Then he looked at his phone. There was a message from Priya, sent to the whole incident channel at 15:10:

> *Thanks all. Good, fast work. Special thanks to Bilal for the regular updates: exactly what I needed in my meeting. More of this please.*

He read it twice. *Exactly what I needed.* Not *perfect English*. Not *beautiful*. *What I needed.*

He thought about Marta's words from the first week. *Clear is better than clever.* For the first time, he really understood what she meant. Priya didn't care about his grammar mistakes, not today. She cared that every ten minutes, she knew what was happening.

But he still wanted to get the grammar right. Because next time, the person reading might not be as kind as Priya.

---

## A word for you before you sleep

Today you learned the tense of **now**: of live incidents, of changes, of things in progress. And you learned that some verbs, like *know*, *need* and *contain*, don't like *-ing*, because they're not actions: they're states. If you remember one thing from today, remember Priya's message: in a crisis, the most valuable English is English that tells people, clearly and often, what is happening. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **[N1] Comms:** short for **communications**. Being "on comms" in an incident means you write the updates for everyone else.
- **[N2] Present continuous** (also called **present progressive**): *am/is/are + -ing*. Used for things happening now, temporary situations and changes.
- **[N3] Temporary:** for a short time, not forever. The opposite is **permanent**.
- **[N4] Anomaly detection:** finding things that are different from normal, for example a server that suddenly sends ten times more data than usual. Say *a-NOM-a-ly*.
- **[N5] State:** a condition, a way that something **is**, not an action that it **does**. *Knowing* and *owning* are states. *Running* and *scanning* are actions.
- **[N6] Narrate:** to describe what is happening, as it happens, like a football commentator.
