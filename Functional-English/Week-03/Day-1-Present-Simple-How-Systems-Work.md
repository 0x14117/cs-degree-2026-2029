# English Week 3, Day 1: The Present Simple: How Systems Work

**Type:** Lecture
**Time:** about 1 hour 10 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Last week:** the sentence (subject + verb, word order, capitals, no fragments or run-ons) and questions (*do/does/did*, **QASV**, indirect questions, short answers). Bilal asked the question nobody asked: *who decides when to escalate?*
- **Today:** the **present simple**: *The firewall **blocks** traffic. The script **runs** every night.* How to describe facts, routines, and **how a system works**. The famous **-s**.
- **Tomorrow:** the **present continuous** (*Someone **is scanning** our network*), and verbs that never take *-ing*.

## Our story: The tour (English, Chapter 11)

On Monday, Priya stopped at Bilal's desk.

"Bilal, two new people start in HR today: Grace and Tom. Every new starter gets a ten-minute tour of the SOC. Usually Kev does it, but Kev's on leave. Can you do it at eleven?"

"Me?" said Bilal.

"You," said Priya. "You were new two weeks ago. You remember what's confusing." And she was gone.

At eleven, Grace and Tom stood in front of the big screen with the world map. They were friendly, and completely non-technical. Grace had a notebook. Bilal took a breath.

"This is the SOC," he began. "Here, the analysts are watching the network. The SIEM is collecting all the logs from all the computers, and it is making alerts when it is seeing something bad. Then the analyst is checking the alert. Every night, the system is making a backup..."

Grace was writing fast. Tom was nodding. But Tom's face had the look Bilal knew very well, because he'd had it himself, two weeks ago: the polite nod of someone who understands about half.

"Sorry," said Tom. "Is it doing that **now**? The backup?"

"No," said Bilal. "It is making it every night."

Tom looked more confused.

Marta, who was walking past with a coffee, stopped. She waited until the tour was finished, and Grace and Tom had gone back to HR. Then she sat on the edge of his desk.

"Good tour," she said. "Nice and short. Good examples. But one problem. You used *-ing* for everything. *The SIEM is collecting. The analyst is checking. The system is making a backup every night.* So Tom thought all of it was happening right now, this minute, in front of him."

"What's the difference?"

"*The SIEM **collects** logs.* That's what it **always** does. That's its **job**. *The SIEM **is collecting** logs* means: look, right now, it's doing it. Maybe it doesn't usually do it." She drank her coffee. "When you explain how something **works**, you need the simplest tense in English. The one you think is too easy."

> **Big question for you:** To explain how something works, you must first understand what it **always** does, not just what it is doing at one moment. A firewall blocks traffic every second of every day, but you never **see** it doing it. How do you describe something that is always happening, but invisible? And how much of what you know about computers is about what they always do, and how much is about what they're doing now?

---

## Today's goals

By the end of today, you will be able to:

1. Know **when** to use the present simple: facts, routines, schedules, and how things work.
2. Make the present simple correctly, with the **-s** for *he, she, it*.
3. Spell and **say** the *-s* ending correctly: *blocks, runs, pushes*.
4. Use **frequency words**: *always, usually, often, sometimes, never, every night, twice a day*.
5. **Describe a process**: how a login, a firewall or DNS works, step by step.

---

## Part 1: When do we use the present simple?

The **present simple**[N1] is for things that are **generally true**, or that happen **again and again**.

| Use | Examples |
|---|---|
| **Facts**: things that are always true | *Water **boils** at 100°C. HTTPS **uses** port 443.* |
| **How things work**: what a system **does** | *The firewall **blocks** traffic from unknown IPs. The SIEM **collects** logs.* |
| **Routines and habits**: things that happen regularly | *I **check** my queue every morning. The script **runs** every night.* |
| **Schedules and timetables** | *The night shift **starts** at 10 p.m. My lecture **finishes** at 3.* |
| **Documentation**: what a command or function does | *`ls` **lists** the files in a folder. The function **returns** `True` if the password is valid.* |
| **Permanent situations** | *Marta **lives** in Liverpool. Dan **works** in Development.* |

The present simple is **not** usually for things happening **right now**, at this moment. That's tomorrow's tense.

> ✅ *The SIEM **collects** logs.* (its job, always)
> ❌ *The SIEM is collecting logs.* (only correct if you mean: right now, look!)

---

## Part 2: How to make it

The present simple is the **basic verb**, with one change: add **-s** for ***he, she, it*** (and any subject that means **one** person or thing).

| Subject | Verb |
|---|---|
| *I, you, we, they* | ***block*** |
| *he, she, it* | ***blocks*** |
| *the firewall, Marta, the script, my laptop* (= it / she) | ***blocks*** |
| *the firewalls, analysts, users* (= they) | ***block*** |

### The famous -s

This small **-s** is the **most common mistake** in English for learners from almost every country. Because it's small, people forget it. Because people forget it, it's one of the first things a reader or examiner notices.

| ❌ | ✅ |
|---|---|
| *The server **run** Linux.* | *The server **runs** Linux.* |
| *Marta **check** every report.* | *Marta **checks** every report.* |
| *The script **delete** old files.* | *The script **deletes** old files.* |
| *Everyone **use** MFA.* | *Everyone **uses** MFA.* |

**Watch out for these "it" subjects.** They look like more than one, but grammar treats them as **one**:

- *every**one**, some**one**, no**body**, every**thing***: *Everyone **knows**. Nobody **likes** Wireshark.*
- *each* and *every*: *Each user **has** a password. Every server **sends** logs.*
- **long subjects with one main noun**: *The **list** of users **is** long.* *The **log** from the firewalls **shows** the attack.* (The main noun is *list* and *log*, not *users* and *firewalls*.)

### Spelling the -s

| Verb ends in | Add | Examples |
|---|---|---|
| most verbs | **-s** | *block → blocks, run → runs, scan → scans* |
| **-s, -ss, -sh, -ch, -x, -z, -o** | **-es** | *push → pushes, fix → fixes, catch → catches, pass → passes, go → goes, do → does* |
| consonant + **-y** | **-ies** | *try → tries, copy → copies, deny → denies, query → queries* |
| vowel + **-y** | **-s** | *play → plays, deploy → deploys, obey → obeys* |
| ***have*** | ***has*** | *The server **has** two disks.* |

### Saying the -s

The **-s** has three sounds. You don't need to think about this when you write, but when you **speak**, it helps people understand you.

| Sound | After | Examples |
|---|---|---|
| **/s/** | p, t, k, f | *blocks, accepts, stops, hacks* |
| **/z/** | most other sounds | *runs, logs, allows, saves, encrypts... (no: encrypts is /s/)* |
| **/ɪz/** (an extra syllable) | s, z, sh, ch, x, ge | *pushes, fixes, catches, uses, manages* |

**The extra syllable matters.** *Fix* has one syllable; *fixes* has two: *FIX-iz*. *Use* has one; *uses* has two: *YOO-ziz*.

---

## Part 3: Questions and negatives (a quick review)

You learned this last week. It's the same in the present simple: use ***do*** and ***does***, and the main verb goes back to its **basic** form.

| | Positive | Negative | Question |
|---|---|---|---|
| *I/you/we/they* | *They **use** MFA.* | *They **don't use** MFA.* | ***Do** they **use** MFA?* |
| *he/she/it* | *It **uses** MFA.* | *It **doesn't use** MFA.* | ***Does** it **use** MFA?* |

❌ *It doesn't uses.* ❌ *Does it uses?* → The **-s** is already on ***does***. Don't add it twice.

---

## Part 4: How often? Frequency words

Routines need **frequency words**[N2]: words that say **how often**.

### One-word frequency adverbs

| 100% | | | | | 0% |
|---|---|---|---|---|---|
| ***always*** | ***usually*** | ***often*** | ***sometimes*** | ***rarely*** / ***hardly ever*** | ***never*** |

**Where do they go?** (Remember Week 2.)
- **Before** the main verb: *Kev **always** talks fast. The backup **usually** finishes by 2 a.m.*
- **After** *am/is/are*: *The VPN **is often** slow. Marta **is never** late.*
- *Sometimes* can also go at the **start**: ***Sometimes** the scan misses open ports.*

### Time phrases

These usually go at the **end** of the sentence.

| Phrase | Example |
|---|---|
| ***every*** + time | *The script runs **every night**. We patch **every month**.* |
| ***once / twice / three times*** + ***a*** + time | *The SIEM checks for updates **twice a day**. We test backups **once a month**.* |
| ***on*** + day(s) | *I work at Northstar **on Mondays and Thursdays**.* |
| ***at*** + clock time | *The night shift starts **at 10 p.m.*** |
| ***in the*** + part of the day | *I read security news **in the morning**.* |

> 💭 **Pause and think:** A **cron job**[N3] on Linux runs a command on a schedule: every night at 2 a.m., every Monday, every five minutes. When you describe a cron job in English, you use the present simple and a time phrase: *This job **runs** **every night at 2 a.m.*** The grammar matches the system: something that happens again and again, on a schedule.

---

## Part 5: Describing a process

A **process**[N4] is a series of steps that happens again and again in the same order. In security, you'll describe processes all the time: how a login works, how a firewall decides, how an attack works, how your team handles an alert. Use the **present simple**, and **sequence words**.

### Sequence words

| Start | Middle | End |
|---|---|---|
| ***First,*** | ***Then,*** / ***Next,*** / ***After that,*** | ***Finally,*** |
| | ***When*** + something happens, ... | ***At the end,*** |
| | ***If*** + something is true, ... | |

### Example 1: How a password login works

> *First, the user **types** a username and password. Then the browser **sends** them to the server over HTTPS. The server **hashes** the password and **compares** the hash with the hash in its database. If the two hashes **match**, the server **creates** a session and **sends** a cookie to the browser. If they **don't match**, the server **returns** an error. Finally, the browser **uses** the cookie for the next requests, so the user **doesn't need** to log in again.*

### Example 2: How DNS works (simple version)

> *When you **type** a website name, such as `example.com`, your computer **needs** its IP address. First, it **checks** its own cache. If the address **isn't** there, it **asks** a DNS resolver, usually at your internet provider. The resolver **finds** the address and **sends** it back. Then your browser **connects** to that IP address. The resolver also **stores** the answer for a while, so the next request **is** faster.*

### Useful verbs for processes

| | | | |
|---|---|---|---|
| *send / receive* | *request / respond* | *check / verify* | *store / save* |
| *compare / match* | *forward / redirect* | *allow / block / deny* | *encrypt / decrypt* |
| *create / delete* | *read / write* | *return* | *log / record* |
| *connect (to)* | *resolve* | *trigger* | *generate* |

Notice: every verb is in the present simple, and every *it*, *the server*, *the browser* has the **-s**.

> 💭 **Pause and think:** Look at Example 1. Could you draw it as a flowchart? Each sentence is one box, or one arrow. Clear process writing and a clear flowchart are the same thing: one step, one sentence, in order. If you can't draw it, you probably can't write it clearly either.

---

## Part 6: Common mistakes

| Mistake | ❌ | ✅ |
|---|---|---|
| Forgetting the -s | *The firewall block traffic.* | *The firewall **blocks** traffic.* |
| -s with *they* | *The servers **sends** logs.* | *The servers **send** logs.* |
| -s twice | *It doesn't **works**.* | *It doesn't **work**.* |
| -ing for routines | *Every night, the script **is running**.* | *Every night, the script **runs**.* |
| *be* + verb | *The server **is send** logs.* | *The server **sends** logs.* |
| Spelling | *It **trys**. It **fixs**.* | *It **tries**. It **fixes**.* |
| Frequency word position | *I check **always** my email.* | *I **always** check my email.* |

---

## Summary (read twice)

- **Present simple:** facts, how things work, routines, schedules, documentation, permanent situations.
- **Form:** basic verb; **-s** for *he/she/it* and any **one** thing (*the firewall, Marta, everyone, each user*).
- **Spelling:** *-es* after *s, sh, ch, x, o* (*pushes, fixes, does*); *-ies* after consonant + *y* (*tries*); *have → has*.
- **Sound:** /s/ *blocks*, /z/ *runs*, /ɪz/ *pushes* (extra syllable).
- **Negatives and questions:** *doesn't / does* + **basic verb**. Never two *-s*.
- **Frequency:** *always, usually, often, sometimes, rarely, never* before the verb (after *is*). *Every night, twice a day, on Mondays, at 2 a.m.* at the end.
- **Processes:** present simple + *First, Then, Next, When, If, Finally*. One step, one sentence.

---

## Checklist: tick when done

- [ ] Wrote five sentences about how a tool or system works, with *it* + **-s**.
- [ ] Wrote five sentences about my weekly routine, with frequency words.
- [ ] Wrote the spelling table in my notebook, with two new examples for each row.
- [ ] Said *fixes, pushes, uses, manages* aloud, with the extra syllable.
- [ ] Copied Example 1 (login) and underlined every verb.
- [ ] Wrote a short process (5 to 7 sentences) for something I know: how `ping` works, how I make tea, how I submit a lab.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**The -s check.** After you write anything, do one fast check just for the **-s**. Find every verb that comes after *he, she, it*, a name, or a single thing (*the server, the user, everyone*). Does it have its **-s**? This one check fixes the most common mistake in English. It takes thirty seconds.

## Study tip

**Read documentation aloud.** Open the help page for a command or a Python function you use (for example, `python -m pydoc print`, or the Python docs for `len()`). Documentation is written almost completely in the present simple: *Return the length of an object.* Read three descriptions aloud. Notice how short and clear they are.

---

## Revision questions

1. Which sentences use the present simple **correctly** for their meaning? (a) *The firewall blocks port 23.* (b) *Look! Someone tries to log in right now.* (c) *I check the logs every morning.* (d) *The night shift is starting at 10 p.m. every day.*
2. Write the *he/she/it* form: (a) *scan* (b) *fix* (c) *try* (d) *deploy* (e) *go* (f) *have* (g) *catch* (h) *deny*
3. Correct the mistakes: (a) *The script delete old logs.* (b) *The users sends a request.* (c) *It doesn't supports IPv6.* (d) *Everyone use the VPN.*
4. Put the frequency word in the right place: (a) *I check my queue first.* (always) (b) *The VPN is slow on Mondays.* (often) (c) *Kev talks slowly.* (never)
5. Make a question and a negative: *The server uses HTTPS.*
6. Write three sentences about your **weekly routine** with *every*, *once a week* and *on* + day.
7. Put these steps in order, and add *First, Then, Next, Finally*: *the server sends the web page back / you type the address / your browser shows the page / your browser sends a request to the server.*

## Homework

1. **Describe a process you know well**, in 6 to 8 sentences: for example, how `ping` works, how you push code to GitHub, how a phishing attack works, or how your university login works. Use the present simple, sequence words, and at least **five** verbs from the Part 5 table.
2. **The -s check.** Do the -s check on your process. Underline every verb after a "one thing" subject. Fix any missing **-s**.
3. **Say it.** Read your process aloud and record it. Listen for the **-s** sounds. Are they there?

---

## Connections: how today links to everything else

- **Week 2:** *do/does* in questions and negatives. Now you use them with the present simple every day.
- **4301COMP (Computer Systems Architecture):** the fetch–decode–execute cycle is a **process**: *First, the CPU **fetches** the instruction from memory. Then it **decodes** it...* Try describing it in English, with today's grammar.
- **Python Module:** Python docs say what a function **does**: *`print()` **writes** text to the screen.* That's the present simple.
- **Week 9:** reading documentation and CVEs. They're full of present simple: *The application **does not validate** user input.*
- **Week 17:** the security report. *The application **stores** passwords in plain text.* A finding describes how the system **works** (badly).
- **Tomorrow:** the present continuous: what is happening **now**.

## End of English, Chapter 11

That afternoon, Bilal opened a blank document and typed: **How the SOC works (for new starters).**

He wrote it the way Marta had said. The simplest tense. The one he thought was too easy.

> *The SOC watches Northstar's computers and network, 24 hours a day. Every computer, server and firewall sends its logs to a system called the SIEM. The SIEM collects the logs and looks for signs of attacks. When it finds something suspicious, it creates an alert. An analyst checks each alert. If the alert is a real attack, the analyst stops it and tells the team. If it isn't, the analyst closes it. Every night at 2 a.m., the system makes a backup of everything.*

Eight sentences. He did the -s check: *watches, sends, collects, looks, finds, creates, checks, stops, tells, isn't, closes, makes.* Twelve **-s** endings. He'd forgotten two of them in his first version.

He sent it to Grace and Tom, with a short message: *Here's a short version of the tour, in writing. Ask me anything!*

Twenty minutes later, Tom replied:

> *Thanks Bilal, this is brilliant. I actually get it now. Can I share it with the rest of HR? Nobody in our team knows what the SOC does!*

Bilal looked at the eight sentences. Two weeks ago, he couldn't write one ticket note. Now HR wanted to share his document.

*The simplest tense,* he thought. *The one I thought was too easy.*

---

## A word for you before you sleep

The present simple looks easy, so most people stop paying attention to it, and that's why the little **-s** is the most common mistake in English. But today you saw how powerful it is. It's the tense of **how things work**: of documentation, of explanations, of facts. If you can explain how a system works, simply, in the present simple, you can explain almost anything in security. Tomorrow: what's happening **right now**.

---

## Notes (hard words explained)

- **[N1] Present simple:** the basic present tense: *I work, she works*. Used for facts, routines and how things work.
- **[N2] Frequency:** how often something happens. *Frequency words: always, often, never...*
- **[N3] Cron job:** on Linux, a command that runs automatically on a schedule (every hour, every night, every Monday...). Say *kron*.
- **[N4] Process:** a series of steps that happen in order, to do something. (In computing, a "process" is also a running program. Here we mean the general meaning.)
