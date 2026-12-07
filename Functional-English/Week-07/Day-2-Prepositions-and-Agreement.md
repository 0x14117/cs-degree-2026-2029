# English Week 7, Day 2: Prepositions and Agreement: *in, on, at, within* and *The list of users is*

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** **nouns and articles**: countable and uncountable (*information, data, malware*: no *-s*), *much / many*, *fewer / less*, ***a** URL* but ***an** IP*, *a* for new and *the* for known, no article for general ideas. Bilal found 31 uncountable nouns in his notebook, including *homework*.
- **Today:** **prepositions**: *in, on, at* for time and place; *by, until, within, during* for deadlines; the prepositions of IT (*on the server, in the log, over HTTPS, behind a proxy*); and verbs that need (or don't need) a preposition. Then **agreement**: making the verb match the real subject.
- **Tomorrow:** the workshop. You'll proofread a terrible ticket, and fix every small word.

## Our story: Within (English, Chapter 32)

On Thursday morning, Bilal opened the night shift's tickets with his coffee, as he always did. The third one stopped him.

> ***INC-2026-0219-03** — Unknown admin account created on FS-02*
> *02:10 Alert: new admin account "svc-backup2" created on FS-02.*
> *02:10 Couldn't confirm who created it. Waited 15 mins as per Bilal's briefing.*
> *02:25 Escalated to Tier 2 (on-call: Kev).*
> *02:31 Kev confirmed: IT Infrastructure (Ravi's team) created it for an emergency backup fix. Legit. Closed.*
> *— Nadia*

*Waited 15 mins as per Bilal's briefing.*

Bilal read it twice. Then he opened the escalation page. Rule 2: *If an admin account is created, and you can't confirm who created it **within** 15 minutes, you must escalate to Tier 2.*

*Within.* Not *after*. Not *in*. He opened the recording of his talk on his phone, and found the place.

*"...and if you can't confirm who created it, you must escalate **in** fifteen minutes."*

He'd said **in**. And Nadia had understood exactly what he'd said. *In fifteen minutes* = *fifteen minutes from now*. So she'd waited.

He walked to Marta's desk with his phone. She listened to the recording, and read the ticket.

"Nothing bad happened," she said. "It was Ravi's team. But if it had been an attacker..."

"Fifteen minutes," said Bilal. "Fifteen minutes with an admin account. Because of one preposition."

Marta nodded. "*In fifteen minutes* means the clock runs, and then you act. *Within fifteen minutes* means you act **any time before** the clock runs out: as soon as possible. *After fifteen minutes* means you wait. Three tiny words. Three different instructions." She paused. "Prepositions are the hardest words in English. For everyone. I still get them wrong."

"What should I do?"

"What do you think you should do?"

Bilal thought. "Tell Nadia. Tell the night shift. Say it was my mistake, not theirs. And explain *within*." He thought again. "And thank Nadia, because she wrote down exactly what she did and why. If she hadn't written *as per Bilal's briefing*, we'd never have found it."

"Good," said Marta. "That's what a good ticket is for."

> **Big question for you:** Nadia did exactly what Bilal **said**, not what he **meant**. Whose mistake was it? In a security team, instructions go from person to person, shift to shift, under stress, often at night. How can we make instructions that **can't** be misunderstood? Is it even possible?

---

## Today's goals

By the end of today, you will be able to:

1. Use ***at, on, in*** for **time**: *at 02:10, on Thursday, in February*.
2. Use ***by, until, within, during, in, after*** correctly for **deadlines** and **durations**.
3. Use ***at, on, in*** for **place**, including IT places: *on the server, in the log, at port 443*.
4. Use the prepositions of IT: ***over** HTTPS, **behind** a proxy, **through** the VPN, **via** email, **from**... **to**...*
5. Use the right preposition after common verbs and adjectives, and **none** where English doesn't want one (*discuss **~~about~~**, explain **~~me~~***).
6. Make the verb **agree** with the real subject: *The list of users **is**...*

---

## Part 1: Time: *at, on, in*

| ***at*** (a point) | ***on*** (a day) | ***in*** (a longer period) |
|---|---|---|
| ***at** 02:10, **at** 3 p.m., **at** midnight* | ***on** Thursday, **on** 19 February* | ***in** February, **in** 2026* |
| ***at** night* | ***on** Monday morning* | ***in** the morning / afternoon / evening* |
| ***at** the weekend* (UK) | ***on** my birthday* | ***in** the summer, **in** winter* |
| ***at** the start / end of the shift* | ***on** the first day* | ***in** Week 7, **in** Q1* |

**Pattern:** *at* = a point on the clock. *on* = a day on the calendar. *in* = a month, a year, a part of the day.

**No preposition** before ***this, next, last, every, today, tomorrow, yesterday***:
> *We patched it **last** Tuesday.* (❌ *on last Tuesday*)
> *I'll see you **next** week.* (❌ *in next week*)
> *The scan runs **every** night.* (❌ *at every night*)

---

## Part 2: Deadlines and durations

This is where prepositions become **instructions**. Get them wrong, and people do the wrong thing.

| Preposition | Meaning | Example |
|---|---|---|
| ***within*** 15 minutes | **any time before** 15 minutes have passed (as soon as possible, and no later) | *Escalate **within** 15 minutes.* |
| ***in*** 15 minutes | **15 minutes from now** (the clock runs, then it happens) | *The meeting starts **in** 15 minutes.* |
| ***after*** 15 minutes | **when** 15 minutes have passed, not before | *The session closes **after** 15 minutes of no activity.* |
| ***by*** 5 p.m. | **not later than** 5 p.m. (a deadline: once) | *Send the report **by** 5 p.m.* |
| ***until*** 5 p.m. | **all the time** up to 5 p.m. (a state that continues, then stops) | *The server will be down **until** 5 p.m.* |
| ***during*** the upgrade | **at some time** inside a period, or all through it | *The VPN was slow **during** the upgrade.* |
| ***for*** two hours | a length of time | *The server was down **for** two hours.* |
| ***from*** 22:00 ***to / until*** 23:00 | start and end | *Maintenance: **from** 22:00 **to** 23:00.* |

### The two big traps

**1. *by* or *until*?**
- ***by*** = a deadline. Something happens **once**, at any time before then. *Please reply **by** Friday.*
- ***until*** = something **continues**, and stops then. *I'll be in the office **until** 6.*
- ❌ *Please send it until Friday.* ✅ *Please send it by Friday.*

**2. *in* or *within*?**
- In rules and instructions, ***within*** is almost always what you mean. *In* sounds like a countdown.
- ✅ *You must reset the password **within** one hour.* ⚠️ *You must reset the password in one hour.* (= one hour from now?)

> 💭 **Pause and think:** In Bilal's story, one preposition created a 15-minute gap for an attacker. In code, a wrong operator (`<` instead of `<=`) creates an "off-by-one" bug that might let one extra request through, or block one too many. Prepositions in instructions are like operators in code. Most of the time, a small mistake does nothing. But sometimes, it's the whole security hole. Which instructions in your life, your work or your studies are written with prepositions that could be read two ways?

---

## Part 3: Place: *at, on, in*

| ***at*** (a point, a place for a purpose) | ***on*** (a surface, a platform, a line, a list) | ***in*** (inside a container) |
|---|---|---|
| ***at** the office, **at** my desk, **at** university* | ***on** the server, **on** the network* | ***in** the log, **in** the folder, **in** the file* |
| ***at** the door, **at** reception* | ***on** the website, **on** the screen, **on** page 3* | ***in** the email, **in** the database, **in** the report* |
| ***at** home, **at** work* | ***on** Windows, **on** Linux, **on** my phone* | ***in** the cloud, **in** the code, **in** the SOC* |
| ***at** 203.0.113.40* (an address) | ***on** the list, **on** the wiki, **on** the dashboard* | ***in** Liverpool, **in** Pakistan, **in** the UK* |
| ***at** port 443* (or ***on*** *port 443*: both are used) | ***on** the phone* (= talking) | ***in** a meeting, **in** a call* |

**Tip for IT:** files, logs, emails, folders and databases are **containers** → ***in***. Servers, networks, websites, platforms and operating systems are **platforms** → ***on***.

> *The malware is **in** a folder **on** the server.*
> *I found the IP **in** the firewall log.*
> *The page is **on** the wiki, **in** the SOC section.*
> *The app runs **on** Linux.*

---

## Part 4: The prepositions of IT

| Preposition | Meaning | Example |
|---|---|---|
| ***over*** | using a protocol or a connection | *The data is sent **over** HTTPS. They talked **over** the phone.* |
| ***behind*** | protected by, hidden by | *The server sits **behind** a firewall / a proxy / a load balancer.* |
| ***through*** | passing through a system | *Staff connect **through** the VPN. The attacker got in **through** an old server.* |
| ***via*** | by way of, using | *We'll send it **via** email. The update is installed **via** Intune.* |
| ***from*** ... ***to*** | direction | *Traffic **from** 198.51.100.23 **to** the mail server.* |
| ***across*** | all over, everywhere in | *The worm spread **across** the network.* |
| ***against*** | to attack or to test something | *a brute-force attack **against** the VPN; test the app **against** the OWASP Top 10* |
| ***under*** | (a load, an attack) | *The site is **under** attack. The server crashed **under** heavy load.* |
| ***out of*** | not inside, no longer having | *The disk is **out of** space. The laptop is **out of** date.* |
| ***up to date*** / ***out of date*** | current / old | *Keep your software **up to date**.* |

---

## Part 5: Verbs, adjectives and their prepositions

Some verbs and adjectives **always** take the same preposition. Learn them **together**, as one unit.

### Verb + preposition

| ✅ | ✅ | ✅ |
|---|---|---|
| *log **in to** / log **into** the system* | *connect **to** the VPN* | *reply **to** an email* |
| *depend **on** something* | *listen **to** someone* | *wait **for** an answer* |
| *look **at** the logs* | *look **for** evidence* | *look **into** a problem* (= investigate) |
| *belong **to** someone* | *apply **for** a job* | *agree **with** someone, agree **to** a plan* |
| *report something **to** someone* | *escalate **to** Tier 2* | *ask **for** help* |

### Adjective + preposition

| ✅ | ✅ | ✅ |
|---|---|---|
| *responsible **for*** | *aware **of*** | *interested **in*** |
| *good **at**, bad **at*** | *similar **to*** | *different **from*** |
| *vulnerable **to*** | *familiar **with*** | *afraid **of*** |
| *in charge **of*** | *based **on*** | *compatible **with*** |

> *The server is **vulnerable to** SQL injection.*
> *Ravi is **responsible for** IT infrastructure.*
> *Are you **familiar with** Wireshark?*

### No preposition! The verbs that Urdu speakers add one to

These verbs take a **direct object**. **No** preposition.

| ❌ | ✅ |
|---|---|
| *We discussed **about** the incident.* | *We **discussed** the incident.* (but: *We talked **about** it.*) |
| *Please explain **me** the problem.* | *Please **explain the problem to me**.* |
| *Can you reply **me**?* | *Can you **reply to me**?* |
| *I contacted **with** the vendor.* | *I **contacted** the vendor.* |
| *The attacker accessed **to** the server.* | *The attacker **accessed** the server.* (but noun: ***access to** the server*) |
| *We reached **to** the office.* | *We **reached** the office.* / *We **arrived at** the office.* |
| *She entered **in** the room.* | *She **entered** the room.* |
| *Return it **back**.* | ***Return** it.* (*return* already means *back*) |
| *According to me, ...* | ***In my opinion**, ... / **I think** ...* (*according to* is for other people: *according to Marta*) |

---

## Part 6: Agreement: the verb matches the real subject

**Agreement**[N1] means: a singular subject → a singular verb (*is, has, shows*); a plural subject → a plural verb (*are, have, show*). Easy, until there's a **long subject**.

### Find the head noun

In a long subject, find the **main noun** (the **head**[N2]). The words after *of*, *in*, *from*, *with* don't change the verb.

| Subject | Head noun | Verb |
|---|---|---|
| ***The list** of users* | *list* (one) | ***is*** *out of date.* |
| ***One** of the servers* | *one* | ***has*** *no patch.* |
| ***The logs** from the firewall* | *logs* (many) | ***show*** *the attack.* |
| ***The number** of alerts* | *number* (one) | ***has*** *increased.* |
| ***Each** of the analysts* | *each* (one) | ***has*** *a laptop.* |
| ***The access** to the HR folders* | *access* (uncountable) | ***was*** *removed.* |

### More agreement rules

| Rule | Example |
|---|---|
| ***every, each, everyone, nobody, someone*** → singular | ***Every** user **has** MFA. **Nobody has** logged in. **Everyone is** here.* |
| **Uncountable** nouns → singular | *The **data is** encrypted. The **information was** wrong. The **news is** good.* |
| ***a number of*** (= several) → plural; ***the number of*** → singular | ***A number of** users **have** reported it. **The number of** reports **is** growing.* |
| ***there is*** + singular / uncountable; ***there are*** + plural | ***There is** an alert. **There is** a lot of traffic. **There are** three alerts.* |
| ***neither of / either of*** → singular in writing | ***Neither of** the logs **shows** the login.* |
| Team, company, board (UK) → singular **or** plural | *The **team is** / **are** working on it.* (both OK in British English) |

---

## Summary (read twice)

- **Time:** *at* 02:10 / night / the weekend; *on* Thursday / 19 February; *in* February / 2026 / the morning. No preposition before *this, next, last, every*.
- **Deadlines:** ***within*** = any time before (rules!); ***in*** = from now; ***after*** = when it has passed; ***by*** = deadline (once); ***until*** = continues, then stops; ***during***; ***for***.
- **Place:** containers (*log, file, folder, email, database*) → *in*; platforms (*server, network, website, Windows, wiki, list*) → *on*; points (*desk, door, address, port*) → *at*.
- **IT:** *over HTTPS, behind a firewall, through the VPN, via email, from... to..., vulnerable to, up to date.*
- **No preposition:** *discuss, explain [it to me], contact, access, reach, enter, return.*
- **Agreement:** find the **head noun**. *The list of users **is**. One of the servers **has**. Every user **has**. The data **is**.*

---

## Checklist: tick when done

- [ ] Wrote 3 sentences each with *at, on, in* for time.
- [ ] Wrote a deadline sentence with *within*, *by* and *until*, and explained the difference out loud.
- [ ] Wrote 5 sentences about where things are in IT (*in the log, on the server...*).
- [ ] Learned 10 verb + preposition pairs as units.
- [ ] Fixed the "no preposition" mistakes in Part 5 without looking.
- [ ] Found the head noun in 5 long subjects and chose the verb.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Copy prepositions, don't guess them.** Prepositions don't follow logic. They follow habit. When you read a good sentence at work (an email from Priya, a page in the documentation, a CVE description), copy the whole **chunk**: *vulnerable **to***, *responsible **for***, *escalate **to***, *within 15 minutes*. Never learn the verb without its preposition. After a few months, the right one will "sound" right.

## Study tip

**The deadline test.** Look at the deadlines and rules in your university emails, your coursework briefs and your work instructions. Underline every *by, until, within, in, after*. For each one, ask: *what exactly does this mean? When exactly must I act?* You'll find at least one that could be read two ways. University deadlines are almost always ***by***: *Submit **by** 23:59 on 12 March.*

---

## Revision questions

1. *at, on* or *in*? (a) ___ 02:10 (b) ___ Thursday (c) ___ February (d) ___ night (e) ___ the morning (f) ___ 19 February (g) ___ 2026 (h) ___ the weekend.
2. Correct the mistakes: (a) *We patched it on last Tuesday.* (b) *Please send the report until Friday.* (c) *We discussed about the incident.* (d) *Please explain me the problem.*
3. *within, in, by* or *until*? (a) *You must escalate ____ 15 minutes.* (b) *The meeting starts ____ 10 minutes. Hurry!* (c) *Please reply ____ Friday.* (d) *The server will be offline ____ 6 p.m.*
4. *in* or *on*? (a) *the IP is ___ the log* (b) *the app runs ___ Linux* (c) *the file is ___ the folder* (d) *the page is ___ the wiki* (e) *the malware was ___ the email*.
5. Complete with a preposition: (a) *The server is vulnerable ___ SQL injection.* (b) *Ravi is responsible ___ the network.* (c) *Traffic is sent ___ HTTPS.* (d) *The server sits ___ a firewall.* (e) *Staff connect ___ the VPN.*
6. *is* or *are*? (a) *The list of users ___ out of date.* (b) *One of the servers ___ down.* (c) *The logs from the firewall ___ very long.* (d) *Every analyst ___ a laptop.* (*has / have*) (e) *The data ___ encrypted.*
7. Rewrite Rule 2 of the escalation page as an instruction for a new analyst, using ***within***, and explain in one sentence why *in* would be dangerous.

## Homework

1. **Ten chunks.** Write 10 verb/adjective + preposition chunks from today on cards (*vulnerable to, responsible for, escalate to...*). Write a security sentence for each.
2. **Where is it?** Describe your own computer and network in 8 sentences, using *in, on, at, over, behind, through* (*My files are in OneDrive, on Microsoft's servers. My router is behind...*).
3. **Say it.** Read your 8 sentences aloud, and record them. Listen for the small words: are they there?

---

## Connections: how today links to everything else

- **Week 3:** the present simple and *-s*: *The list of users **is**...* is the same rule as *he work**s***, with a longer subject.
- **Week 5:** *for* and *since*. Today, the other time prepositions.
- **Week 6:** the escalation page. Rules need exact prepositions: *within 15 minutes*.
- **Tomorrow:** the workshop: a ticket full of article, preposition and agreement mistakes.
- **Week 13:** reading technical documentation: CVE descriptions are full of *vulnerable to, via, allows... to...*.

## End of English, Chapter 32

Bilal wrote to the night shift before lunch. He rewrote it three times. The third time, he took out two apologies, because Marta said one was enough.

> ***Subject:** Escalation Rule 2 — "within 15 minutes", not "in 15 minutes" (my mistake)*
>
> *Hi all,*
>
> *In Monday's briefing, I said that you must escalate an unknown admin account "**in** 15 minutes". That was my mistake. The page says "**within** 15 minutes", which means **as soon as you can, and no later than** 15 minutes. Please don't wait for 15 minutes. If you can't confirm who created the account, escalate straight away.*
>
> *Nadia, thank you: your ticket on Wednesday night said exactly what you did and why, and that's how we found the problem. Nothing bad happened (it was IT), but it could have been 15 minutes for an attacker.*
>
> *Thanks,*
> *Bilal*

Nadia replied twenty minutes later, from home, where she'd clearly just woken up.

> *Ha. "In" vs "within". The most dangerous preposition in the SOC. Got it, thanks for the honesty. N.*

Kev replied too, to everyone.

> *For the record, I said "in a minute" to my mum in 1998 and I still haven't tidied my room.*

---

## A word for you before you sleep

Today you learned that the smallest words can carry the biggest meanings: *within* or *in*; *by* or *until*. Prepositions are hard in every language, and the only way to learn them is **chunk by chunk**, sentence by sentence, for years. Native speakers don't know the rules either; they just know what sounds right. You'll get there the same way: by reading, copying and noticing. Tomorrow: you'll proofread a ticket that has every mistake from this week.

---

## Notes (hard words explained)

- **[N1] Agreement (grammar):** when two words match in number (singular/plural) or person. The verb must "agree with" its subject: *he **works**, they **work**; the list **is**, the lists **are**.*
- **[N2] Head noun:** the main noun in a group of words. In *the list of users in Finance*, the head noun is ***list***. The other words just describe it.
