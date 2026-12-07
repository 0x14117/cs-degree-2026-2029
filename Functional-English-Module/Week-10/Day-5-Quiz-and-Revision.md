# English Week 10, Day 5: Quiz and Revision

**Type:** Revision + quiz
**Time:** about 1 hour
**You need:** your English notebook, your grammar card, a pen, a pen of a different colour, a timer. **No dictionary and no translator during the quiz.**

---

## Yesterday, today, tomorrow

- **Yesterday:** 20 exercises. Bilal got 18/20: no commas around *Marta who learned English at 23* (a name is always non-defining), and a full stop **inside** the backticks. Ayesha rewrote her *About me* page with one *and then*.
- **Today:** revise the week, a 30-minute quiz, then mark it.
- **Next week:** **the passive and conditionals**: *The data **was encrypted**. **If** the input **is not checked**, an attacker **can**...* How to explain **how** a vulnerability works: the cause, the condition and the effect.

## Our story: A list of facts (English, Chapter 50)

On Tuesday, Bilal got his first university lab report back. Networking, Dr Okafor's module: *Capture and explain a TCP handshake.* He had worked on it for two weekends. He had captured the packets in Wireshark, labelled every one, checked every number twice.

The mark was 58%.

At the bottom of the last page, in Dr Okafor's small, careful handwriting:

> *Your technical work is accurate and complete. However, your discussion reads like a list of facts. You tell me what happened in each packet, but not **why** it happened, or what would happen if it didn't. I can see that you understand. Show me.*

Bilal read it on the bus. Then he read it again, and his face went hot. *However.* The important part came after *however*. He'd taught that to Ayesha two weeks ago.

He opened the report at the discussion section.

> *The client sent a SYN packet. The server sent a SYN-ACK packet. The client sent an ACK packet. The connection was established. The sequence numbers increased. Data was sent. The client sent a FIN packet. The connection was closed.*

Eight sentences. Every one of them was correct. Not one of them was joined to another. It was Bilal's MFA note from last month. It was Ayesha's *and then*, without even the *and then*.

That evening, he sat with Marta in the kitchen of the office (she was eating a yoghurt; he was eating nothing), and showed her the page.

She read it, and didn't take out her red pen.

"You know what's wrong," she said.

"No arrows."

"No arrows. Dr Okafor already knows **what** happens in a TCP handshake. He's known for thirty years. He wants to know if **you** know why." She tapped the first line. "Why does the client send a SYN?"

"**To** ask the server for a connection. **So that** both sides can agree on the starting sequence numbers."

"Why does the server answer with SYN-ACK, not just ACK?"

"**Because** it has to do two things at once: accept the client's number, and send its own."

"And if the last ACK never arrives?"

"Then the server waits, and the connection is **half-open**. **Which** is how a SYN flood works: an attacker sends thousands of SYNs and never finishes, **so** the server runs out of space for new connections."

Marta put down her spoon. "Bilal. You just said, in thirty seconds, everything that's missing from your report. **To, so that, because, if, which, so.** You don't have a knowledge problem. You have an arrow problem. And you fixed that problem for 520 people last week."

"That was for the intranet."

"It's the same skill. A lab report, a ticket, an intranet page: they're all explanations. The reader is different. The arrows are the same."

He rewrote the discussion that night. It was still eight facts. But now they were four sentences, joined by *to, because, so that, if* and *which*, and the last one was about SYN floods.

He didn't send it to Dr Okafor. The mark was the mark. He put it in his notebook, under the old version, with the date.

> **Big question for you:** Dr Okafor wrote: *I can see that you understand. Show me.* Is there a difference between **knowing** something and **showing** that you know it? Have you ever known an answer in your head, but lost marks (or respect) because you couldn't explain it? Which of those two skills does a career need more?

---

## Part 1: Revision (20 minutes)

### Week 10 in one page

| Day | Big idea | Remember |
|---|---|---|
| **1** | Linking words | **Seven jobs:** addition, contrast, cause, result, condition, purpose, example. **Three types:** joining words (*and, but, or, so*: comma before); clause words (*because, although, if, unless, when, whereas, so that*: comma after the clause only if it comes first); sentence connectors (*however, therefore, as a result, in addition, for example*: full stop or semicolon before, comma after). **No** *however* comma splice. **Classic mistakes:** *although... but*, *because... so*, *because of* + sentence, *despite of*, *despite* + sentence, *even* alone, *so that* for cause. **Register:** *so, but, also* (chat, email) / *therefore, however, in addition* (reports). **Like salt:** one main link per sentence; not a list, not a maze. |
| **2** | Relative clauses and punctuation | ***who*** (people), ***which*** (things), ***that*** (both, defining only), ***whose*** (possession), ***where*** (places). **Defining** (no commas: tells you **which one**) vs **non-defining** (commas: extra information about **all** of them). Names are always non-defining. **Cover test.** Shorten: leave out the object pronoun; *-ing*; past participle. ***which*** for a whole idea. **Colon** (explains or lists), **semicolon** (two equal sentences), **brackets** (abbreviations, extra information), **apostrophes** (*it's* = it is; *its* = belonging; *users'* = of two users), **quotation marks** (button names, exact messages). **Commands:** code formatting, exact text, punctuation outside, don't start a sentence with lowercase code, clear placeholders, code blocks, exact error messages, **warnings first**. |
| **3** | Workshop: an explanation | Most important point **first**. Group, then find the arrows. Find the **danger** (the sentence that could cause harm if misread), and make it impossible to misread. Friendly register for all staff. Say it out loud with simpler links. |
| **4** | Practice | One sentence, one arrow. Find the arrows in what you read. |

### Quick self-test (out loud)

1. Name the seven jobs, with two linking words for each.
2. Why is *We blocked the IP, however the attacker came back* wrong? Fix it in **two** ways.
3. *because* or *because of*? *despite* or *although*? Give an example of each.
4. What's the difference between *Delete the files that are old* and *Delete the files, which are old*?
5. Why must *Priya, who is Head of Security, ...* have commas?
6. *its* or *it's*? Give an example of each.
7. Say three rules for writing commands inside sentences.
8. Explain the TCP handshake (or any process you know) in 30 seconds, with at least four linking words.

### Your vocabulary notebook

You should have **about 195** words now. This week's key words: *linking word, clause, connector, comma splice, register, relative clause, defining, non-defining, placeholder, intranet, exception, postpone, half-open*. Mark each **[C]** or **[U]**.

---

## Part 2: The quiz (30 minutes)

**Rules:** no dictionary, no translator, no lessons. Timer: **30 minutes**. Total: **24 marks**.

### Part A: Multiple choice (8 marks, 1 each)

**1.** *The update failed ____ a network error.*
(a) because (b) because of (c) although (d) so that

**2.** Which sentence is **correct**?
(a) *The patch is out, however we can't install it yet.*
(b) *The patch is out. However, we can't install it yet.*
(c) *The patch is out however, we can't install it yet.*
(d) *The patch is out, however, we can't install it yet.*

**3.** Which linking word shows **purpose**?
(a) *as a result* (b) *whereas* (c) *so that* (d) *since*

**4.** Which sentence is **correct**?
(a) *Although the alert was false, but we checked it.*
(b) *Despite of the alert was false, we checked it.*
(c) *Although the alert was false, we checked it.*
(d) *Despite the alert was false, we checked it.*

**5.** *Block the IP addresses, which are on this list.* What does the comma mean?
(a) Block only the addresses on the list. (b) Block all the addresses; by the way, they're all on the list. (c) Don't block any addresses. (d) Nothing: the comma doesn't change the meaning.

**6.** *Ravi is the manager ____ team restored the backups.*
(a) who (b) which (c) whose (d) where

**7.** Which is correct?
(a) *The firewall lost it's rules.* (b) *The firewall lost its rules.* (c) *The firewall lost its' rules.* (d) *The firewall lost it rules.*

**8.** Which is the best way to write a command in a sentence?
(a) *Run `whoami.`* (b) *`whoami` shows your username.* (c) *Run `whoami` to see your username.* (d) *Run Whoami to see your username.*

### Part B: Short answers (10 marks, 2 each)

**9.** Join each pair with the word in brackets. Punctuate correctly. (1 each)
(a) *MFA was enabled. The attacker got in.* (**although**, at the start)
(b) *The certificate expired. Nobody could connect to the VPN.* (**as a result**)

**10.** Each sentence has **one** mistake. Correct it. (½ each)
(a) *The login failed because of the password was wrong.*
(b) *Because the disk was full, so the backup failed.*
(c) *He clicked the link even he had done the training.*
(d) *Despite of the warning, she opened the file.*

**11.** Join with a **relative clause**. Add commas if needed. (1 each)
(a) *Kev wrote the script. He works on the night shift.*
(b) *Users will be contacted on Monday. Their passwords were found online.*

**12.** Add commas only where they're needed. Then write **D** (defining) or **N** (non-defining). (½ each)
(a) *The laptops that were stolen were encrypted.*
(b) *Jess who works in the SOC wrote the notes.*
(c) *Staff who haven't done the training will get a reminder.*
(d) *FS-02 which stores HR files was patched on Tuesday.*

**13.** Rewrite this **Teams message** as **one** sentence for an **incident report**. Use formal linking words and no contractions. (2)
> *The alert didn't fire cos the rule was off, so we didn't spot it till Monday.*

### Part C: Write an explanation (6 marks)

**14.** Write a short explanation for the staff intranet: ***Why can't I use my personal email for work files?*** Use **80 to 110 words**. Use these facts. You don't need them all.

> *Personal email isn't monitored by Northstar's security tools. Files sent there leave the company's protection. If your personal account is hacked, the attacker gets the files too. Client contracts are confidential. Last year, a company in Manchester was fined after an employee forwarded client data to Gmail. Use OneDrive to share files instead. OneDrive keeps files encrypted and lets you control who sees them. Questions: service desk, 4444.*

**Requirements:** the most important point first; at least **four** linking words from at least **three** jobs; at least **one** relative clause, correctly punctuated; **one** colon; friendly register.

Marking for 14: **1** most important point first; **1** clear grouping (rule, reason, what to do instead); **1** four or more linking words from three or more jobs, correctly punctuated; **1** relative clause, correctly punctuated; **1** colon used correctly, and right register for all staff; **1** correct grammar, with no *however* comma splices.

---

## Part 3: Mark it (10 minutes)

1. Open [Answers.md](Answers.md), section **Day 5: Quiz answers**.
2. Mark in a different colour. Use the marking points honestly for Part C.
3. Your mark out of 24 × 20 ÷ 24 = your mark out of 20. Write it in [PROGRESS.md](../PROGRESS.md).

| Mark /20 | What to do |
|---|---|
| 17 to 20 | Go on to Week 11. |
| 13 to 16 | Go on, and do the Day 4 study tip every day next week: find the arrows in one paragraph. |
| 10 to 12 | Repeat Day 1, Parts 2 and 3, and Day 2, Part 2, and the Day 4 exercises you got wrong. |
| under 10 | Repeat the week. Joining ideas is the bridge between sentences and real writing. Everything in Part 2 stands on it. |

## Part 4: Close the week

1. **Top mistakes:** update "My top 10 mistakes". Is the *however* comma splice on it? A missing comma before a non-defining *which*? Put ***however / therefore = full stop before, comma after*** on your grammar card.
2. **Words:** count and write the number.
3. **Recording:** Week 10: your one-minute Report Phishing explanation (Day 3, Task 5).
4. **One sentence:** the most important thing you've learned this week. (Use a linking word in it!)
5. **Rewrite something old.** Like Bilal with his lab report, take one piece of your own writing from the last month (a ticket, an email, a university paragraph). Find the place where it reads like a list of facts. Add the arrows. Keep both versions.

## Checklist: tick when done

- [ ] Did the revision and self-test out loud.
- [ ] Reviewed my vocabulary notebook.
- [ ] Did the quiz in 30 minutes, with no help.
- [ ] Marked it and wrote my mark in PROGRESS.md.
- [ ] Updated my top mistakes, word count and recordings.
- [ ] Rewrote one old piece of writing with arrows.

## Skill tip

**Ask "why?" after every fact.** When you write an explanation (a lab report, an incident summary, a ticket), read each sentence and ask: *Why? So what? What if not?* If the answer is important, it belongs in the text, joined with *because*, *so*, *so that* or *if*. This is exactly what Marta did to Bilal in the kitchen, and what Dr Okafor wanted. Your reader can't ask you. Ask yourself first.

## Study tip

**Teach the logic, not only the facts.** When you study for your degree, don't just learn *what* happens (the client sends SYN). Learn *why* (to ask for a connection), and *what if not* (a half-open connection, a SYN flood). Say each topic out loud with at least three arrows. If you can't find the arrows, you've found the part you don't really understand yet. That's the part to study.

---

## Connections: how today links to everything else

- **Week 11:** the passive and conditionals. *If the final ACK **is never received**, the connection **remains** half-open.* Next week, you'll explain vulnerabilities with cause, condition and effect.
- **Week 12:** the paragraph. Bilal's new four sentences are almost a paragraph. Next-but-one week, you'll learn the shape: topic sentence, support, closing sentence.
- **Week 15:** summaries and sources: writing about what you've read, for university and for work.
- **Your degree:** every lab report, essay and exam answer you write at university is an explanation. Dr Okafor isn't the only lecturer who wants arrows.

## End of English, Chapter 50

This is the paragraph Bilal wrote that night, in his notebook, under the old one.

> *To open a TCP connection, the client first sends a SYN packet, which contains its starting sequence number. The server replies with a SYN-ACK, because it must do two things at once: acknowledge the client's number and send its own. The client then sends a final ACK, so that both sides agree on both numbers and data can flow. If that final ACK never arrives, the server keeps the half-open connection waiting, which is exactly the weakness that a SYN flood attack exploits: thousands of SYNs, and no ACKs, until the server has no space left for real users.*

Four sentences. Ninety-nine words. Seven arrows.

He took a photo of the two versions, one above the other, and sent it to Marta with no message.

She replied at 23:40, which she never did.

> *That's a 70. Next time, write the second one first.*

Then, a minute later:

> *P.S. Dr Okafor is right. "I can see that you understand. Show me." That's the best feedback you'll ever get. Keep it.*

He did. He tore the last page out of the lab report, and stuck it inside the front cover of his English notebook, next to the old sticky note from his first day: ***SORRY, COULD YOU SAY THAT AGAIN?***

Now there were two.

---

## A word for you before you sleep

This week, you learned to join your ideas: seven jobs, three types, the punctuation that goes with each, the commas that change meaning, and the rules that keep commands safe inside sentences. You turned lists into explanations, and mazes into plain English. And in the story, Bilal learned that the skill he'd used for 520 colleagues was the same skill his lecturer was asking for. That's the secret of Part 2: it's not "English for work" and "English for university". It's **one** English, for readers who can't ask you what you meant. Next week: the passive and conditionals.

---

## Notes (hard words explained)

- **Lab report:** a piece of writing for university that describes a practical experiment: what you did, what happened, and what it means.
- **TCP handshake:** the three messages (SYN, SYN-ACK, ACK) that two computers exchange to start a TCP connection. You'll study it in your networking modules.
- **Half-open connection:** a connection that has started but not finished the handshake.
- **SYN flood:** a denial-of-service attack that sends many SYN packets and never completes the handshake, so the server fills up with half-open connections.
