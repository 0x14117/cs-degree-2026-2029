# English Week 2, Day 2: Questions and Negatives

**Type:** Lecture
**Time:** about 1 hour 10 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** the sentence: subject + verb + complete idea; English word order (S, V, O, place, time); capital letters; **fragments** and **run-on sentences**. Bilal rewrote 15 ticket notes. Marta: *"Better than half the notes in this SOC."*
- **Today:** **questions** and **negatives**. *be* and *do/does/did*. *Wh-* questions. Questions that sound polite, not like an accusation. How to ask a good technical question.
- **Tomorrow:** the workshop. You'll describe your computer setup, and ask questions about someone else's.

## Our story: You have permission? (English, Chapter 7)

On Thursday morning, at 10:15, Bilal's queue suddenly filled up. Forty alerts in five minutes. All from the same internal IP address: **10.0.5.12**. Port scans. Hundreds of ports. Many servers.

His heart started to race. An internal machine, scanning the network. This could be an attacker who was already inside.

He looked up the IP in the asset list. *10.0.5.12: test server, owner: Dan Walsh (Development).*

Bilal didn't know Dan. He'd seen him in the kitchen: tall, headphones, always in a hurry. He opened Teams and typed fast:

> *Why you are running scanner on 10.0.5.12? You have permission for this? It is making 40 alerts. You did not inform SOC.*

He pressed Enter.

Two minutes later, Dan replied.

> *Who are you?*

Then, one minute later:

> *I don't need "permission" from the SOC to test my own server, thanks.*

Bilal stared at the screen. Why was Dan angry? He had only asked a question.

Marta came back from a meeting and read the messages over his shoulder. She was quiet for a moment.

"Read your message again," she said. "But read it like you are Dan. You don't know Bilal. Someone you never met says: *Why you are doing this? You have permission? You did not inform.*"

Bilal read it again, as Dan.

"It sounds..." he said slowly, "like a police officer."

"It sounds like an accusation[N1]," said Marta. "And you didn't mean that. You meant: *Hello, I see something strange, is it you?* Your question was a good question. But the English made it sound angry." She pulled a chair over. "Let's fix two things. The grammar of questions. And the **tone** of questions."

> **Big question for you:** Bilal asked a correct and important question: is this scan you, or is it an attacker? But because of how he asked, Dan felt attacked, and stopped wanting to help. How much of communication is **what** you ask, and how much is **how** you ask? Have you ever said something true, and it still went wrong?

---

## Today's goals

By the end of today, you will be able to:

1. Make questions and negatives with ***be***: *Is it...? It isn't...*
2. Make questions and negatives with ***do, does, did***: *Does it run? It doesn't run.*
3. Make ***Wh-*** questions in the correct order: *Where **are** the logs? Why **did** the backup fail?*
4. Make **indirect questions** that sound polite: *Do you know where the logs **are**?*
5. Use **short answers**: *Yes, it is. No, it doesn't.*
6. Ask a **good technical question**, with context, and with the right tone.

---

## Part 1: Questions and negatives with *be*

With the verb ***be*** (*am, is, are, was, were*), it's easy:

- **Question:** move *be* to the **front**.
- **Negative:** add ***not*** after *be*.

| Statement | Question | Negative |
|---|---|---|
| *The server **is** down.* | ***Is** the server down?* | *The server **is not** (**isn't**) down.* |
| *They **are** online.* | ***Are** they online?* | *They **are not** (**aren't**) online.* |
| *The alert **was** real.* | ***Was** the alert real?* | *The alert **was not** (**wasn't**) real.* |
| *I **am** on the night shift.* | ***Am** I on the night shift?* | *I **am not** (**I'm not**) on the night shift.* |

**Short forms** (*isn't, aren't, wasn't, weren't, I'm not*) are normal in speaking, chat and informal emails. In formal reports, write the full form: *is not, was not*.

---

## Part 2: Questions and negatives with *do, does, did*

With **all other verbs** (*run, check, work, block, use, know...*), English needs a **helper verb**[N2]: ***do***, ***does*** or ***did***.

| Time | Who | Helper |
|---|---|---|
| present | *I, you, we, they* | ***do*** |
| present | *he, she, it* | ***does*** |
| past | everyone | ***did*** |

### Questions

| Statement | Question |
|---|---|
| *You **use** Linux.* | ***Do** you **use** Linux?* |
| *The script **runs** every night.* | ***Does** the script **run** every night?* |
| *The user **clicked** the link.* | ***Did** the user **click** the link?* |

### Negatives

| Statement | Negative |
|---|---|
| *We **patch** on Tuesdays.* | *We **don't** (do not) **patch** on Tuesdays.* |
| *It **works**.* | *It **doesn't** (does not) **work**.* |
| *She **opened** the file.* | *She **didn't** (did not) **open** the file.* |

### The most important rule: the helper takes the ending

When you use ***does*** or ***did***, the main verb goes back to its **basic form**[N3]. The **-s** and the **-ed** move to the helper. The main verb doesn't change.

| ❌ Wrong | ✅ Right | Why |
|---|---|---|
| *Does it **runs**?* | *Does it **run**?* | *does* already has the -s |
| *It doesn't **works**.* | *It doesn't **work**.* | *doesn't* already has the -s |
| *Did you **checked** it?* | *Did you **check** it?* | *did* is already past |
| *I didn't **went**.* | *I didn't **go**.* | *did* is already past |

Think of it like a function: ***does*** and ***did*** take the tense, so the main verb doesn't need to.

---

## Part 3: *Wh-* questions

***Wh-* questions** ask for information, not just *yes* or *no*.

| Word | Asks about | Example |
|---|---|---|
| ***What*** | a thing, an action | *What did the alert say?* |
| ***Where*** | a place | *Where are the logs?* |
| ***When*** | a time | *When did the attack start?* |
| ***Who*** | a person | *Who owns this server?* |
| ***Why*** | a reason | *Why did the backup fail?* |
| ***How*** | a way, a method | *How did they get in?* |
| ***Which*** | one from a group | *Which server is it?* |
| ***How many / How much*** | a number, an amount | *How many users clicked? How much data was stolen?* |
| ***How long*** | time | *How long was the server down?* |
| ***How often*** | frequency | *How often do you back up?* |

### The word order: QASV

Most *Wh-* questions use this order. Remember **QASV**:

| **Q**uestion word | **A**uxiliary (helper) | **S**ubject | **V**erb (+ the rest) |
|---|---|---|---|
| *Where* | *are* | *the logs* | *?* |
| *Why* | *did* | *the backup* | *fail?* |
| *How* | *do* | *you* | *reset the password?* |
| *What* | *is* | *Dan* | *testing?* |
| *When* | *does* | *the shift* | *start?* |

**The helper comes before the subject.** This is the most common mistake for Urdu and Pashto speakers, because in Urdu, the question word just goes into the normal sentence: *aap kya kar rahe hain?* (you what are doing?).

| ❌ Common mistake | ✅ Correct |
|---|---|
| *Why you are running a scan?* | *Why **are you** running a scan?* |
| *What you did yesterday?* | *What **did you** do yesterday?* |
| *Where the logs are?* | *Where **are the logs**?* |
| *How this works?* | *How **does this** work?* |
| *Why you didn't tell us?* | *Why **didn't you** tell us?* |

### Special case: *Who* and *What* as the subject

When ***who*** or ***what*** is the **subject** (you're asking **who did** the action), you **don't** use *do/does/did*:

| Asking about the **subject** (no *did*) | Asking about the **object** (with *did*) |
|---|---|
| ***Who changed** the password?* (someone changed it: who?) | ***Who did** you **call**?* (you called someone: who?) |
| ***What happened**?* | ***What did** the attacker **take**?* |
| ***Which server crashed**?* | ***Which server did** they **attack**?* |

❌ *Who did change the password?* ❌ *What did happen?* (Wrong, unless you want strong emphasis.)

---

## Part 4: Polite questions and indirect questions

### Statements with a question mark

In speech, people sometimes ask a question with statement order and a rising voice: *You're running a scan?* This is **informal**, and it can sound **surprised** or even **suspicious**. In writing, and with people you don't know, use **real question order**.

### Soft starts

At work, a question that starts **directly** can sound like an order or an accusation. Add a **soft start**:

| Direct (can sound rude) | Soft (polite) |
|---|---|
| *Why is the server down?* | ***Do you know** why the server is down?* |
| *Where are the logs?* | ***Could you tell me** where the logs are?* |
| *Who owns this IP?* | ***Do you know** who owns this IP?* |
| *Did you run a scan?* | ***Quick question:** did you run a scan this morning?* |

### Indirect questions: the order changes back!

After soft starts like ***Do you know...?***, ***Could you tell me...?***, ***I'm not sure...***, ***I'd like to know...***, the second part uses **statement order** (subject before verb), and **no** *do/does/did*.

| Direct question | Indirect question |
|---|---|
| *Where **are the logs**?* | *Do you know where **the logs are**?* |
| *Why **did the backup** fail?* | *Could you tell me why **the backup failed**?* |
| *What **does this script** do?* | *I'm not sure what **this script does**.* |
| *When **is** the meeting?* | *Do you know when **the meeting is**?* |

For **yes/no** questions, use ***if*** or ***whether***:

| Direct | Indirect |
|---|---|
| ***Is** the VPN working?* | *Do you know **if** the VPN **is** working?* |
| ***Did** Dan **run** a scan?* | *Could you check **whether** Dan **ran** a scan?* |

> 💭 **Pause and think:** Why do you think the word order "goes back to normal" in indirect questions? Look at *Do you know where the logs are?* The real question is at the **start** (*Do you know...?*). The second part is just information inside it, like a value inside a variable.

---

## Part 5: Short answers

In English, people often don't answer just *yes* or *no*. They add the subject and the helper verb. It sounds **more polite** and **more complete**.

| Question | Short answer: yes | Short answer: no |
|---|---|---|
| *Is the server up?* | *Yes, it **is**.* | *No, it **isn't**.* |
| *Are you on shift tonight?* | *Yes, I **am**.* | *No, I'**m not**.* |
| *Does it use MFA?* | *Yes, it **does**.* | *No, it **doesn't**.* |
| *Did the user click?* | *Yes, he **did**.* | *No, he **didn't**.* |

Use the **same helper** as the question: *Does...? → Yes, it does.* Not *Yes, it is.*

### Negative questions: a trap

*Didn't you get my email?* Answer about the **fact**, not about the question:
- You **got** it → *Yes, I did.*
- You **didn't** get it → *No, I didn't.*

(In Urdu, people often answer the opposite way: *"Haan, nahi mili"*. In English, *yes* always goes with a **positive** verb, and *no* with a **negative** one.)

---

## Part 6: How to ask a good technical question

When you ask for help at work, on Stack Overflow, on a forum, or from your lecturer, a **good question** gets a **fast, useful answer**. A bad question gets no answer, or an annoyed one.

A good technical question has **four parts**:

| Part | What | Example |
|---|---|---|
| **1. Context** | What are you doing? Where? | *I'm triaging alerts from 10.0.5.12, a test server.* |
| **2. What you see** | The exact problem, with facts | *Since 10:15, it has made 40 port-scan alerts against 12 servers.* |
| **3. What you know or tried** | So they don't repeat it | *The asset list says you own it.* |
| **4. The question** | One clear question | *Is this a scan you're running? If yes, I'll close the alerts.* |

Now look at Bilal's message again, and a better version:

> ❌ *Why you are running scanner on 10.0.5.12? You have permission for this? It is making 40 alerts. You did not inform SOC.*

> ✅ *Hi Dan, I'm Bilal from the SOC (new junior analyst). Quick question: are you running a scan from 10.0.5.12 this morning? Since 10:15, we've had about 40 port-scan alerts from it. If it's you, no problem: I'll just close them. If not, we need to look at it quickly. Thanks!*

What changed?

- A **greeting**, and **who** he is.
- A **soft start**: *Quick question:*.
- **Correct question order**: *are you running...?*
- **Facts**, not blame: *40 alerts since 10:15*.
- **No accusation**: *You have permission? You did not inform* is gone.
- What he will **do** with the answer.
- *Thanks!*

---

## Summary (read twice)

- ***be*** questions: move *be* to the front: ***Is** it down?* Negatives: *is**n't**, are**n't**, was**n't***.
- **Other verbs:** use ***do / does / did***: ***Does** it run? It **doesn't** run. **Did** you check?* The helper takes the -s or -ed; the main verb stays basic: ~~*Does it runs?*~~ ~~*Did you checked?*~~
- ***Wh-* questions: QASV** order: *Why **did the backup** fail?* Not ~~*Why the backup failed?*~~
- ***Who / What* as subject:** no *did*: *Who changed the password? What happened?*
- **Polite:** soft starts (*Do you know..., Could you tell me..., Quick question:*). **Indirect questions** use statement order: *Do you know where the logs **are**?*
- **Short answers:** *Yes, it does. No, I didn't.* Yes = positive, no = negative.
- **Good technical question:** context, what you see, what you tried, one clear question. Facts, not blame.

---

## Checklist: tick when done

- [ ] Made five *be* questions and five *be* negatives.
- [ ] Made five *do/does/did* questions, and checked that the main verb has no -s or -ed.
- [ ] Wrote the QASV table in my notebook, with three examples of my own.
- [ ] Fixed the five "common mistake" questions in Part 3, without looking.
- [ ] Turned five direct questions into indirect questions.
- [ ] Rewrote one question I asked in English this week, using the four parts.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Read your question as the other person.** Before you send a question, especially to someone you don't know, or someone more senior, read it once as **them**. Does it sound like a question, or like an accusation? Is it clear what you need? Would **you** want to answer it? Five seconds of checking can save a working relationship.

## Study tip

**Collect good questions.** When you see a well-asked question (on Stack Overflow, in a forum, from a classmate), copy it into your notebook. Notice the **soft start**, the **word order** and the **context**. After a few weeks, you'll have a set of models for any situation.

---

## Revision questions

1. Make questions: (a) *The VPN is slow.* (b) *They were online.* (c) *The script runs at midnight.* (d) *Marta checked the logs.*
2. Make negatives: (a) *The password is strong.* (b) *He uses MFA.* (c) *We patched the server.* (d) *I know the answer.*
3. Correct the mistakes: (a) *Does the firewall blocks it?* (b) *I didn't saw the alert.* (c) *Why you are angry?* (d) *Where the backup is?*
4. Write a question for each answer. Use the word in brackets. (a) *The attack started at 3 a.m.* (when) (b) *Dan owns the server.* (who) (c) *They got in with a stolen password.* (how)
5. Make these questions indirect: (a) *Where is the report?* (b) *What does this command do?* (c) *Is the server patched?*
6. Give a short answer: (a) *Does the server use HTTPS?* (yes) (b) *Did you close the ticket?* (no) (c) *Is Kev on shift?* (yes)
7. Make this message polite and clear: *Why your laptop is not updated? You must do it.*

## Homework

1. **Ten questions.** Write ten questions you could ask a new classmate or colleague about their computer, their studies or their job. Use at least **five** different question words, and at least **two** indirect questions.
2. **Say them aloud.** In *Wh-* questions, your voice usually goes **down** at the end. In yes/no questions, it usually goes **up**. Record yourself asking five of them.
3. **Fix one real question.** Find a question you asked in English this week (in chat, in an email). Rewrite it using the four parts of a good technical question.

---

## Connections: how today links to everything else

- **Day 1 (the sentence):** a question is a sentence too: subject, verb, the right order, and a question mark.
- **Week 1 (survival sentences):** *Could you say that again? Could you speak more slowly?* These are **polite questions** with *could you*. Now you know why they work.
- **Python Module:** Python errors tell you exactly what's wrong. Learn to ask about them well: paste the **exact** error, say what you **expected**, say what you **tried**.
- **Week 13 (emails and chat):** a whole week on messages at work: tone, asking for help, escalation.
- **Week 14 (bug reports):** a bug report is a very structured technical question to a developer: *here is what I see; here is what I expected; can you fix it?*
- **Tomorrow:** the workshop: describe your setup, and ask about someone else's.

## End of English, Chapter 7

Bilal wrote the new message. Marta read it, changed one word (*scan* to *scan or test*), and nodded.

But before he sent it, Bilal added something at the start:

> *Hi Dan, sorry, my first message sounded rude. My English is still improving, and I didn't mean it like that.*

Then the rest. Then Send.

This time, Dan replied in thirty seconds.

> *Ha, no worries! Yeah, that's me, I'm testing a new scanner config before we roll it out. Sorry, I should've told the SOC first. It'll be done by 11. I'll give you a heads-up next time 👍*

And then, a minute later:

> *Your English is fine btw. Better than my Polish, and I've lived with a Polish flatmate for 3 years 😂*

Bilal laughed out loud. Marta, at the next desk, raised one eyebrow.

"What's funny?"

"Dan," said Bilal. "He says he lived with a Polish flatmate for three years, and he still can't speak Polish."

"Of course he can't," said Marta. "Nobody can speak Polish. Not even the Poles." She went back to her screen, and Bilal thought he saw her smile.

He opened his vocabulary notebook and wrote:

> ***heads-up** (noun, informal): a warning that something will happen. "I'll give you a heads-up next time."*
> ***roll out** (phrasal verb): to start using something new, for everyone. "before we roll it out."*

---

## A word for you before you sleep

Today you learned how English asks: *Is it...? Does it...? Why did...? Do you know where...?* That's grammar. But you also learned something bigger: a question has a **tone**, and the tone can open a door or close it. You will ask thousands of questions in your career: to colleagues, clients, lecturers, interviewers. Ask them clearly, ask them kindly, and people will want to answer. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **[N1] Accusation:** saying that someone did something wrong. *An accusation* (noun), *to accuse* (verb).
- **[N2] Helper verb (auxiliary verb):** a verb that helps the main verb make a question, a negative or a tense: *do, does, did, be, have, will, can*...
- **[N3] Basic form (base form):** the simplest form of a verb, like in the dictionary: *run, check, go, be*. No -s, no -ed, no -ing.
