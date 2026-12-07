# English Week 4, Day 2: The Past Continuous and Timelines

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** the **past simple** (*The attacker **stole** the password*), *-ed* spelling and sounds, and **40 irregular verbs**. The invoice story: £18,000, and one phone call that would have saved it.
- **Today:** the **past continuous** (*While Sarah **was reading** her email, the attacker **was watching***), ***when*** and ***while***, time words, and how to build a clear **incident timeline**.
- **Tomorrow:** the workshop. You'll write a full incident timeline.

## Our story: The USB in the car park (English, Chapter 17)

Thursday, 09:02. Bilal's screen flashed red.

> **EDR ALERT — HIGH. Host: HR-LT-019. User: tom.baker. Process blocked: "Salaries_2026.xlsx.exe" from removable drive E:\**

*Salaries 2026.* With *.exe* at the end. Bilal knew this trick: a program pretending to be a spreadsheet. And *removable drive* meant a USB stick.

"Marta," he said. "Tom from HR. He plugged in a USB."

Marta was already standing up. "Isolate the laptop. Then go and talk to him. Find out exactly what happened, and when. Then write me a timeline."

Bilal isolated the laptop from the network with two clicks, the way Kev had shown him. Then he walked to HR, on the second floor. Tom was sitting at his desk, white-faced, staring at a laptop that had suddenly lost its internet.

"Was it me?" said Tom. "Did I do something?"

"It's okay," said Bilal. "The security software stopped it. I just need to understand what happened. Can you tell me, from the beginning?"

Tom told him. Bilal wrote in his notebook as fast as he could.

Back at his desk, he typed up his timeline:

> *Tom arrive at the car park at 8:40. He is looking for his keys and he find a USB. He take it to the office. At 9:00 he was put it in the laptop. He opens the file because he thought it is the salary file. The EDR block it at 9:02. I isolate the laptop at 9:05.*

He sent it to Marta. She read it, and came over.

"The facts are good," she said. "Everything is there. But the tenses are jumping around like a rabbit. Present, past, present, past." She pointed at the screen. "*At 9:00 he was put it.* What's that?"

"I wanted to say... he was doing it, at 9:00. In the middle of doing it."

"Ah," said Marta. "Then you need a different tense. A tense for **the middle** of things." She pulled up a chair. "And a timeline has rules. Let me show you both."

> **Big question for you:** Tom picked up a USB stick in a car park and plugged it into a work laptop. It seems obvious, now, that he shouldn't have. But he was curious, and he was trying to be helpful: maybe someone lost it, and the name would be inside. How do attackers use **good** human qualities, like curiosity and kindness, against us? And how do you protect people without making them stop being curious and kind?

---

## Today's goals

By the end of today, you will be able to:

1. Make the **past continuous**: *was / were + -ing*.
2. Use it for an action **in progress** at a time in the past.
3. Use ***when*** and ***while*** to show one action **interrupting** another.
4. Choose between the **past simple** and the **past continuous**.
5. Use **time words** to show order: *at 09:02, two minutes later, meanwhile, by 10:00, as soon as*.
6. Write a clear, correct **incident timeline**.

---

## Part 1: How to make it

The **past continuous**[N1] = ***was / were*** + **verb-*ing***. It's the present continuous, moved into the past.

| | Positive | Negative | Question |
|---|---|---|---|
| *I, he, she, it* | *He **was looking** for his keys.* | *He **wasn't looking**.* | ***Was** he **looking**?* |
| *you, we, they* | *They **were watching** the logs.* | *They **weren't watching**.* | ***Were** they **watching**?* |

Same *-ing* spelling as Week 3: *making, scanning, logging, trying, lying*.

---

## Part 2: When do we use it?

### 1. An action in progress at a time in the past

Something was **in the middle** of happening at a certain moment. It started before, and continued after.

> ***At 09:00**, Tom **was sitting** at his desk.*
> ***At 3 a.m. last night**, the backup **was running**.*
> *What **were** you **doing** at 14:00 yesterday?*

Compare:
- *At 09:00, Tom **plugged** in the USB.* (a short action, **at** 09:00: it happened then)
- *At 09:00, Tom **was plugging** in the USB.* (he was in the middle of doing it at 09:00)

### 2. A long action, interrupted by a short one

This is the **most common** use. A **longer** background action (past continuous) is **interrupted**[N2] by a **shorter** action (past simple).

> *Tom **was looking** for his keys **when** he **found** the USB.*
> *I **was eating** lunch **when** the alert **came** in.*
> ***While** the backup **was running**, the server **crashed**.*

Think of it like a timeline:

```
was looking for his keys  ==========================>
                                     |
                                  found the USB
```

The long line is the **past continuous**. The short mark is the **past simple**.

### 3. Two long actions at the same time

> ***While** the attacker **was copying** the files, the analysts **were sleeping**.*
> *Kev **was blocking** the IPs **while** Jess **was calling** the hosting company.*

### 4. Setting the scene

At the start of a story, the past continuous paints the **background**: what was happening when the story began.

> *It **was raining**. The office **was** almost empty. Kev **was eating** a sandwich, and Marta **was reading** a report. Then the screen **turned** red.*

(*was* in *The office **was** almost empty* is the past simple of *be*: a state.)

---

## Part 3: *When* and *while*

| | Usually followed by | Example |
|---|---|---|
| ***when*** | the **short** action (past simple) | *I was eating lunch **when** the alert **came** in.* |
| ***while*** | the **long** action (past continuous) | ***While** I **was eating** lunch, the alert came in.* |

**Comma rule:** if the *when/while* part comes **first**, put a **comma** after it.

- ***While** the backup was running**,** the server crashed.*
- *The server crashed **while** the backup was running.* (no comma)

### Two past simples with *when*: a sequence

When **both** verbs are past simple, the actions happened **one after the other**:

> ***When** the alert **came** in, I **isolated** the laptop.* (first the alert, then I isolated it)
> ***When** the alert **came** in, I **was isolating** another laptop.* (I was already in the middle of something else)

These two sentences mean very different things. In a timeline or a report, the difference matters.

> 💭 **Pause and think:** Look at the two sentences above. In the first one, you **reacted** to the alert. In the second, you were busy, so maybe you **didn't** react straight away. If a lawyer or an auditor[N3] reads your incident report one year later, which tense you chose could matter a lot. Grammar is evidence.

---

## Part 4: State verbs: still no -ing

The rule from Week 3 is the same in the past. State verbs (*know, need, want, believe, own, contain, seem*) use the **past simple**, even for background.

| ❌ | ✅ |
|---|---|
| *Tom **was thinking** it was the salary file.* | *Tom **thought** it was the salary file.* |
| *The USB **was containing** malware.* | *The USB **contained** malware.* |
| *I **was knowing** the IP.* | *I **knew** the IP.* |
| *He **was wanting** to help.* | *He **wanted** to help.* |

(*Tom **was thinking** about lunch* is fine: there, *think* means using your brain, an action.)

---

## Part 5: Time words for stories and timelines

| Use | Words | Example |
|---|---|---|
| **Exact time** | *at 09:02, at midnight, on 4 March* | ***At 09:02**, the EDR blocked the file.* |
| **Order** | *first, then, next, after that, finally* | ***After that**, I isolated the laptop.* |
| **Gaps** | *two minutes later, an hour later, the next day* | ***Three minutes later**, I isolated the laptop.* |
| **Same time** | *while, meanwhile, at the same time* | ***Meanwhile**, Marta called Priya.* |
| **Immediately after** | *as soon as, immediately, straight away* | ***As soon as** I saw the alert, I isolated the laptop.* |
| **Deadline** | *by + time* (= at or before) | ***By** 10:00, we had cleaned the laptop.* |
| **Up to a time** | *until + time* | *The laptop stayed offline **until** 15:00.* |
| **Before / after + -ing** | *before / after + verb-ing* | ***After finding** the USB, Tom took it to the office.* |

**Before and after + -ing:** *Before **opening** the file, Tom checked the name.* ❌ *Before **to open***.

---

## Part 6: How to write an incident timeline

A **timeline** is a list of events, in order, with times. It's one of the most important documents in incident response[N4]. Other people use it to understand what happened, to find the root cause, to write reports and, sometimes, in court.

### The rules

| Rule | Why |
|---|---|
| **1. One event per line.** | Easy to read, easy to check. |
| **2. Past simple** for events. Past continuous only for background (*was looking*). | Events are finished actions. |
| **3. Use the 24-hour clock** and **one time zone** (say which: *UK time* or *UTC*[N5]). | *9:00* could be a.m. or p.m. Different systems use different time zones. |
| **4. Start each line with the time.** | The reader scans down the time column. |
| **5. Say the source** of each fact: a log, a person, a system. | So others can check it. |
| **6. Facts, not guesses.** If you're not sure, say so: *approx.*, *time unknown*, *according to the user*. | A wrong time can lead to a wrong conclusion. |
| **7. Neutral language. No blame.** | *Tom plugged in the USB*, not *Tom stupidly plugged in the USB*. |
| **8. Full sentences**, short. | A stranger must understand every line. |

### Example: the USB incident

**Timeline: INC-2026-0112, USB device on HR-LT-019** (all times UK time, 15 January)

| Time | Event | Source |
|---|---|---|
| approx. 08:40 | Tom Baker (HR) arrived at the staff car park. While he **was looking** for his car keys, he **found** a USB stick on the ground. | Interview with user |
| approx. 08:50 | Tom **took** the USB stick to his desk. He **wanted** to find the owner. | Interview with user |
| 09:01 | Tom **plugged** the USB stick into his laptop, HR-LT-019. | EDR log |
| 09:02 | Tom **opened** a file called `Salaries_2026.xlsx.exe`. He **thought** it was a spreadsheet. | EDR log; interview |
| 09:02 | The EDR **blocked** the file and **sent** a high-severity alert to the SOC. | EDR log |
| 09:05 | Bilal Khan (SOC) **isolated** HR-LT-019 from the network. | EDR console |
| 09:15 | Bilal **interviewed** Tom at his desk. | SOC notes |
| 09:40 | Marta Nowak (SOC) **collected** the USB stick for analysis. | SOC notes |

Look at it:
- Every line starts with a **time**. Two are **approx.**, because they come from Tom's memory, not a log.
- **Past simple** for every event. **Past continuous** once, for background (*was looking*).
- **State verbs** in the past simple: *wanted, thought*.
- The **file name** is in `code` format, exactly as in the log.
- **No blame**: no *careless*, no *should have*. (That comes later, in the review, and even there, it's about **systems**, not about blaming people. Week 22.)

---

## Summary (read twice)

- **Past continuous:** ***was / were + -ing***. An action **in progress** at a past time: *At 09:00, he **was sitting** at his desk.*
- **Long + short:** *He **was looking** for his keys **when** he **found** the USB.* **When** + short (past simple); **while** + long (past continuous). Comma when *when/while* comes first.
- *When I **saw** it, I **called** Marta* (one after the other) vs. *When I saw it, I **was calling** Marta* (already in progress).
- **State verbs**: past simple, not *-ing*: *he **thought**, it **contained**, he **wanted***.
- **Time words:** *at, then, after that, two minutes later, meanwhile, as soon as, by, until, before/after + -ing*.
- **Timeline rules:** one event per line, time first, 24-hour clock, one time zone, source, facts not guesses (*approx.*), neutral, full short sentences.

---

## Checklist: tick when done

- [ ] Wrote five sentences about what I **was doing** at different times yesterday.
- [ ] Wrote five "long + short" sentences with *when* and five with *while*.
- [ ] Explained the difference between *When I saw it, I called Marta* and *When I saw it, I was calling Marta*.
- [ ] Fixed the four state-verb mistakes in Part 4, without looking.
- [ ] Copied the timeline rules into my notebook.
- [ ] Rewrote Bilal's first timeline (from the story) as a correct timeline table.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Ask "What were you doing when...?"** When you interview someone after an incident (a user, a witness, a colleague), this is the most useful question in English. It helps people remember the **background**, and the background often contains the most important clue. *What were you doing when the pop-up appeared? What were you working on when the screen froze?*

## Study tip

**Keep a "day timeline" for one day.** Tomorrow, write a timeline of your own day in your notebook: 24-hour times, one event per line, past simple, and at least **three** "long + short" sentences (*While I was having breakfast, my friend called*). It's boring, and that's the point: you'll practise the grammar without having to think about the content.

---

## Revision questions

1. Make the past continuous: (a) *I / read / the logs* (b) *they / scan / the network* (c) *the server / not / respond* (d) *you / work / from home?*
2. Past simple or continuous? (a) *I (ate / was eating) lunch when the alert (came / was coming) in.* (b) *While Kev (blocked / was blocking) the IPs, Jess (called / was calling) the hosting company.* (c) *At 3 a.m., the backup (ran / was running).*
3. Join with *when* or *while*: (a) *The user was typing his password. The screen froze.* (b) *I was writing the report. Marta called me.*
4. Explain the difference: (a) *When the alert came in, I checked the logs.* (b) *When the alert came in, I was checking the logs.*
5. Correct the mistakes: (a) *Tom was thinking the file was a spreadsheet.* (b) *While I checked the logs, the server was crashing.* (c) *The USB was containing malware.*
6. Complete with *at, as soon as, meanwhile, by, until*: (a) *____ I saw the alert, I isolated the laptop.* (b) *____ 09:02, the EDR blocked the file.* (c) *The server stayed offline ____ 15:00.* (d) *Kev blocked the IPs. ____, Jess called the hosting company.* (e) *____ 10:00, we had a full report.*
7. Turn these notes into **three timeline lines** (time, event, source): *14:10 user call helpdesk, say laptop slow (helpdesk ticket); 14:25 helpdesk find unknown program (helpdesk notes); 14:30 SOC isolate laptop (EDR console).*

## Homework

1. **Interview someone.** Ask a friend or family member about a small problem they had with technology (a lost phone, a hacked account, a virus). Ask: *What were you doing when...? What happened next? When did you notice?* Take notes.
2. **Write a timeline** of their story: 6 to 8 lines, with times (approx. is fine), events and sources (*the user*). Follow the rules in Part 6.
3. **Tell the story aloud** from your timeline, using *when*, *while* and time words. Record it.

---

## Connections: how today links to everything else

- **Yesterday:** the past simple and irregular verbs. Today you used them for every timeline event.
- **Week 3:** the present continuous (*is running*). The past continuous is the same shape: *was running*.
- **Week 5:** the present perfect: *We **have isolated** the laptop.* For status updates **after** the timeline.
- **Week 22:** post-incident reviews and reported speech: *Tom said that he **had found** the USB in the car park.*
- **Python Module:** later, you can write a script that reads log lines, sorts them by time, and prints a timeline. Computers love timelines too.
- **Tomorrow:** the workshop: your own full incident timeline.

## End of English, Chapter 17

Bilal rewrote his timeline as a table. It took him forty minutes. When he finished, he read it from top to bottom, like a stranger would. Time, event, source. Time, event, source.

*While he was looking for his car keys, he found a USB stick on the ground.*

He liked that line. It told you everything: Tom wasn't searching for USB sticks. He was looking for his keys. The USB found **him**.

Marta read it, changed *approx. 08:50* to *approx. 08:45–08:50* ("he can't be sure, so don't pretend he can"), and sent it to Priya.

At 11:30, Marta plugged the USB stick into an isolated analysis machine in the lab. Bilal watched over her shoulder. There was one file on it: `Salaries_2026.xlsx.exe`. When Marta ran it in the sandbox[N6], it tried to connect to a server in another country, and download something else.

"Someone left this in our car park," said Marta quietly. "On purpose. Hoping one of us would pick it up."

"Who?"

"We don't know. Maybe we'll never know." She took the USB out, and put it in a small plastic bag, and wrote the date and time on it. "But I know one thing. If Tom had plugged this in last year, before we had the EDR, we'd be having a very different week."

That afternoon, Priya sent an email to the whole company. It had one sentence at the top, in bold:

> ***If you find a USB stick, don't plug it in. Bring it to the SOC.***

And at the bottom: *Thanks to Tom in HR, who reported it straight away and helped us understand what happened.*

Tom sent Bilal a message on Teams twenty minutes later:

> *Thanks for being so nice about it this morning. I thought I was going to get fired. I owe you a coffee. Or a "brew", as Kev says.*

---

## A word for you before you sleep

Today you learned the tense of the **middle** of things, the past continuous, and how it works with the past simple to tell a story with a background and an event: *He was looking for his keys when he found the USB.* You also learned the rules of a real professional document, the incident timeline. Every serious incident you work on in your career will have one. Now you know how to write it. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **[N1] Past continuous** (also **past progressive**): *was/were + -ing*. Used for actions in progress at a time in the past.
- **[N2] Interrupt:** to stop something in the middle, or to happen in the middle of something else.
- **[N3] Auditor:** a person whose job is to check an organisation's records and processes, to see if they follow the rules.
- **[N4] Incident response:** the work of finding, stopping and recovering from a security incident (an attack, a breach, malware...).
- **[N5] UTC (Coordinated Universal Time):** the world's standard time, the same everywhere. Many logs use UTC. UK time is the same as UTC in winter, and one hour ahead in summer.
- **[N6] Sandbox:** a safe, isolated computer environment where you can run a suspicious file and watch what it does, without danger to real systems.
