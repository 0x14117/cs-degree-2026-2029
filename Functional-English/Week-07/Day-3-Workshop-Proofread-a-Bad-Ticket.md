# English Week 7, Day 3: Workshop: Proofread a Bad Ticket

**Type:** Workshop (practical)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, two pens of different colours (or a red pen, like Marta), a phone to record yourself, your Week 6 risk note

---

## Yesterday, today, tomorrow

- **Yesterday:** **prepositions** (*at 02:10, on Thursday, in February*; ***within*** vs ***in*** vs ***by*** vs ***until***; *in the log, on the server, over HTTPS, behind a proxy*), verbs with no preposition (*discuss, explain it to me, contact, access*), and **agreement** (*The list of users **is***). Nadia waited 15 minutes because of one word.
- **Today:** the workshop. You'll learn a **proofreading method** and Marta's **correction codes**, then proofread Kev's worst ticket (20 mistakes), rewrite it properly, and build your own **error profile**.
- **Tomorrow:** 20 practice exercises.

## Our story: Creative (English, Chapter 33)

On Thursday afternoon, Priya sent an email to the whole SOC.

> ***Subject:** Monthly ticket review — starts tomorrow*
>
> *From tomorrow, I'll pick 10 tickets at random every month and read them as if I were an auditor. I'll be looking for one thing: could someone who wasn't there understand exactly what happened, what we did, and why? Tickets are evidence. In an investigation or an audit, they might be the only record we have.*
> *P.S.*

Ten minutes later, Kev pulled a chair over to Bilal's desk and sat on it backwards.

"Right. Grammar policeman. I need a favour."

"What kind of favour?"

Kev turned his laptop round. "Priya's picking ten at random. I've written about four hundred tickets this year. My tickets are..." He searched for the word. "*Creative*."

Bilal looked at the screen. It was a ticket from Tuesday, about a suspicious script on a Sales laptop. The **investigation** was excellent: Kev had found the cause, isolated the laptop, blocked the IP and cleaned the other mailbox in sixteen minutes. But the **English**...

"You're a native speaker," said Bilal. "How do you make these mistakes?"

"Easy," said Kev. "I'm typing with one hand and eating a sausage roll with the other, and there are three more alerts behind it." He shrugged. "Native speakers don't make **your** mistakes, la. We make **our** mistakes. *Have* and *has*, because we're typing fast. Missing words, because we think faster than we type. Spelling, because nobody checks. *Of* and *off*." He pointed at the screen. "And that one, *until Thursday*, I've no idea. It just came out."

Bilal read it again, slowly. He found twelve mistakes in the first minute. Then he stopped, because he remembered something Marta had taught him in his first week: *Don't read once for everything. Read four times, for four things.*

"Give me twenty minutes," he said.

"You're a legend," said Kev. "I'll get you a sausage roll."

> **Big question for you:** Kev's investigation was excellent, and his English was careless. Bilal's English is careful, but he's slower at investigations. Which matters more in a SOC? Kev says native speakers make "our mistakes" and learners make "your mistakes". Why do you think the two kinds are different? And what does it tell you about your own proofreading: should you look for **everyone's** mistakes, or **your** mistakes?

---

## How to work today

1. Do the tasks **in order**. Task 1 teaches the method you'll use in all the others.
2. Use **two colours**: one for your first draft or first reading, one for corrections.
3. **Don't** look at the answers until you've finished Task 3.
4. Record yourself in Task 5.
5. Self-mark out of 10 at the end.

---

## Task 1: Learn the method and the codes (15 minutes)

### The four-pass method

Professional proofreaders[N1] don't read once and find everything. They read **several times**, each time looking for **one kind** of mistake. Your eyes can only look for one thing at a time.

| Pass | Look for | Ask |
|---|---|---|
| **Pass 1: Meaning** | Is it clear? Is anything missing? | *Could someone who wasn't there understand it?* |
| **Pass 2: Nouns and articles** | *a, an, the*, no article; plurals; uncountables | *Does every singular countable noun have a word in front? Any *informations*?* |
| **Pass 3: Prepositions** | *at, on, in, by, until, within, to, for*; extra prepositions | *Is this preposition a chunk I know? Do I need one at all?* |
| **Pass 4: Verbs** | tense, agreement, *-s*, *have/has* | *What's the head noun? Finished time? Past or present?* |

Then a final **fast** read **aloud**, for spelling, capitals and punctuation. Reading aloud slows your eyes down; you'll hear missing words that your eyes skip.

### Marta's correction codes

Marta doesn't correct your mistakes for you. She marks the **type**, and you fix it yourself. (That's how you learn.) Use these codes when you proofread:

| Code | Means | Example |
|---|---|---|
| **ART** | article missing, extra or wrong | *I isolated **~~laptop~~** → **the** laptop* |
| **U** | uncountable noun with *-s* or *a/an* | ***informations** → **information*** |
| **PL** | plural needed (or not) | *two **list** → two **lists*** |
| **PREP** | preposition wrong, missing or extra | ***in** Tuesday → **on** Tuesday* |
| **AGR** | verb doesn't agree with the subject | *The email **have** → **has*** |
| **T** | wrong tense | *I **have checked** it yesterday → **checked*** |
| **SP** | spelling or capital letter | ***powershell** → **PowerShell*** |
| **P** | punctuation (apostrophe, comma splice, full stop) | ***didnt** → **didn't*** |
| **WO** | word order | *He **won't probably** → **probably won't*** |
| **X** | word not needed: delete it | *I contacted **~~with~~** the vendor* |

### Example: Marta's marks on one of Bilal's old tickets

> *User reported phishing email at Monday. The email have link to fake login page. I blocked the domain in the firewall and informed to the user.*

Marta's marks:

> ***[ART]** User reported **[ART]** phishing email **[PREP]** at Monday. The email **[AGR]** have **[ART]** link to **[ART]** fake login page. I blocked the domain **[PREP]** in the firewall and informed **[X]** to the user.*

Bilal's corrected version:

> ***A** user reported **a** phishing email **on** Monday. The email **has a** link to **a** fake login page. I blocked the domain **on** the firewall and informed the user.*

**In your notebook:** copy the table of codes. Count Marta's marks: how many of each code? Which code appears most?

---

## Task 2: Proofread Kev's ticket (25 minutes)

Here is Kev's ticket. The investigation is excellent. The English has **exactly 20 mistakes**.

> ***Title:** Suspicious powershell on Sales laptop SAL-LT-031*
>
> *(1) At 14:02 in Tuesday, EDR raised alert on laptop SAL-LT-031.*
> *(2) User of the laptop are Ryan Hughes, from the Sales team.*
> *(3) I called to Ryan at 14:10. He said he didnt run anything.*
> *(4) He mentioned a email from a supplier that he opened at the morning, with an Excel attachment.*
> *(5) I looked the email in the mail gateway. The attachment have a macro.*
> *(6) The macro downloads a script from 198.51.100.77 over HTTP and run it. The script tried to send some datas to the same IP.*
> *(7) I isolated laptop at 14:18 and blocked the IP on the firewall.*
> *(8) One of the other users in Sales have received the same email, but she didn't open it.*
> *(9) I deleted both emails from the mailboxs.*
> *(10) Ryan's laptop will be reimaged until Thursday. Waiting the EDR team for the full analysis.*
> *(11) Informations about the IP: it is on two threat intelligence list as a malware C2 server.*

**Do it like this:**

1. **Copy** the ticket into your notebook, leaving a blank line after each line.
2. Do the **four passes** from Task 1. Each pass, mark mistakes with a **code** above the word.
3. Do the final **read aloud**.
4. **Count** your marks. If you have fewer than 20, do one more pass for the code you've found least.
5. Make a table: how many mistakes of each code did you find?

**Hint (only if you need it):** there are 4 **ART**, 3 **U/PL**, 6 **PREP**, 4 **AGR**, and 3 **SP/P**.

---

## Task 3: Rewrite it as a professional ticket (20 minutes)

Correcting the mistakes isn't enough. Priya's question was: *could someone who wasn't there understand exactly what happened, what we did, and why?* Kev's ticket is one long list. Rewrite it with a clear **structure**:

| Section | What goes in it |
|---|---|
| **Title** | short, no articles: what + where (*Malicious macro on Sales laptop SAL-LT-031: contained*) |
| **Summary** | 1 or 2 full sentences: what happened and the status now |
| **Timeline** | times in order, past simple, one event per line |
| **Actions taken** | what we did (present perfect or past simple) |
| **Status** | contained? closed? waiting? (present perfect / present) |
| **Next steps** | who does what, **by** when |

**Rules:**
- Title: no articles. Body: **full sentences**, with articles.
- Times: ***at*** 14:02 ***on*** Tuesday 17 February. Deadlines: ***by***.
- Uncountables: *information, data, malware*.
- Keep **every fact** from Kev's ticket. Add nothing that isn't there.
- 120 to 180 words.

**Check it:**
- [ ] Did the four passes on my **own** rewrite.
- [ ] Every singular countable noun has *a / an / the / his / this*, or another word in front.
- [ ] Every deadline uses ***by***; every rule uses ***within***.
- [ ] Every verb agrees with its head noun.
- [ ] Someone who wasn't there could understand it.

---

## Task 4: Your error profile (15 minutes)

Now proofread **your own** writing. Use your **risk note** from Week 6 (Day 3, Task 4), or your status update from Week 5.

1. Do the four passes. Mark every mistake with a code. Be honest: this is just for you.
2. Count the codes. Fill in this table in your notebook:

| Code | ART | U | PL | PREP | AGR | T | SP | P | WO | X |
|---|---|---|---|---|---|---|---|---|---|---|
| **Number** | | | | | | | | | | |

3. Find your **top two** codes. These are **your** mistakes (remember Kev: *your* mistakes, not *everyone's*).
4. Write them at the top of your "My mistakes" page: *My top two: ___ and ___. From now on, I'll do an extra pass for these two in everything I write.*

---

## Task 5: Say it: a shift handover (15 minutes)

At the end of a shift, analysts often **hand over**[N2] open incidents to the next shift, out loud. Small words matter here too: *by* Thursday, *on* the firewall, *the* laptop.

1. **Prepare** a 45 to 60-second spoken handover of Kev's incident for the night shift, from your Task 3 rewrite. Use: *One incident to hand over... At [time] on [day]... We've isolated... It's contained... Still waiting for... By Thursday...*
2. **Record** it.
3. **Listen** for small words. Did you say *the* laptop, *an* alert, *on* Tuesday, *by* Thursday? (In fast speech, *the* and *a* become tiny: *th'* and *uh*. But they're still there.)
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 7, Shift handover, 1 minute, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Finding mistakes** (Task 2) | fewer than 10 | 10 to 16 | 17 to 20 |
| **Using codes correctly** | no codes | some codes wrong | almost all codes right |
| **Rewrite** (Task 3) | still many mistakes | structure **or** English is good | clear structure **and** clean English |
| **Error profile** (Task 4) | not done | done, but not honest or not finished | top two codes found and written down |
| **Speaking** (Task 5) | did not record | recorded once | recorded twice; small words clear |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Copied the four-pass method and the correction codes.
- [ ] Found the 20 mistakes in Kev's ticket and coded them.
- [ ] Rewrote Kev's ticket with a clear structure.
- [ ] Made my error profile and found my top two codes.
- [ ] Recorded a shift handover twice.
- [ ] Self-marked out of 10 and wrote it in PROGRESS.md.

## Skill tip

**Proofread on paper, or in a different font.** Your brain remembers what you **meant** to write, so it "sees" words that aren't there. Change something to trick it: print it, make the font bigger, change the font, or read it on your phone instead of your laptop. Suddenly, the missing *the* jumps out. Professional editors do this every day.

## Study tip

**Two minutes before Send.** Make a rule for yourself: before you send any email, ticket or message in English at work or university, take **two minutes** and do one pass for your **top two codes** from Task 4. Just two minutes. In a month, you'll make half as many of those mistakes, because you'll start catching them **while** you write.

---

## Connections: how today links to everything else

- **Days 1 and 2:** articles, uncountables, prepositions and agreement: every code in Task 2 comes from this week.
- **Week 2:** your first ticket notes (*checked ip, bad, blocked*). Look how far you've come.
- **Week 4:** timelines. Task 3 uses the same past simple timeline.
- **Week 8:** the midterm. Your error profile tells you what to revise.
- **Week 17:** reports. Every report you ever write should get the four passes.

## End of English, Chapter 33

Twenty minutes later, Bilal turned his laptop round. He'd found nineteen mistakes. Then he read it aloud, very quietly, and found the twentieth: *two threat intelligence list*. His eyes had skipped the missing *s* three times. His ears caught it at once.

Kev read Bilal's version. Then he read his own. Then Bilal's again.

"Mate," he said. "That's the same ticket. But it's like... it's wearing a suit."

"It's the same facts," said Bilal. "I didn't change anything you did. You did everything right. I only changed the small words."

Kev was quiet for a moment, which was unusual.

"My dad left school at fifteen," he said. "He used to say people judge you by your spelling, so learn your spelling. I never listened." He shrugged. "Thought it was for posh people."

He copied Bilal's version into the ticket and saved it. Then he stood up, and turned the chair round the right way.

"I owe you a sausage roll," he said. "And I'm going to do the four-pass thing. Maybe a three-pass thing. Two." He grinned. "One and a half."

On Friday, Priya picked her ten tickets at random. Kev's wasn't one of them.

But on Monday, Bilal noticed that Kev's new tickets had articles in them.

---

## A word for you before you sleep

Today you learned something that most native speakers never learn: **how to check your own writing**, step by step, one kind of mistake at a time. And you found your top two mistakes. That's worth more than any grammar rule, because now you know **where to look**. Every writer makes mistakes: Kev, Marta, Priya, journalists, professors. The difference between good writers and the rest isn't that good writers don't make mistakes. It's that they **find** them before anyone else does. Tomorrow: practice.

---

## Notes (hard words explained)

- **[N1] Proofreader / proofread:** to read a text carefully to find and correct mistakes before other people read it. A **proofreader** is a person whose job is to do this.
- **[N2] Hand over / handover:** to give responsibility for something (an incident, a task) to another person, usually at the end of a shift. *She handed over two open incidents to the night shift. The handover took ten minutes.*
