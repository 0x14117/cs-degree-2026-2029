# English Week 9, Day 1: Reading Skills: Skim, Scan, Guess and Chunk

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours (or two highlighters), a timer

---

## Welcome to Part 2: Working English

Part 1 was about **sentences**: building them correctly, in every main tense, with the right small words. Part 2 is about **using** English at work: reading what other people write, joining ideas, writing clear paragraphs, emails, chat messages, bug reports and summaries.

From this week, the lessons are written in slightly longer sentences, and you'll meet more technical vocabulary without a note for every word. That's on purpose. The skills in this lesson are exactly the skills you need to read them.

## Yesterday, today, tomorrow

- **Last week:** the **Part 1 midterm**. Bilal got 45 out of 50, lost a mark on *exploit* (again) and on *less alerts* (the rule on his own fridge), and learned that the dangerous mistakes come back under pressure. Marta: *"Most of security is reading."*
- **Today:** **reading skills**. Three ways to read (**skimming**, **scanning** and **detailed reading**), how to **guess** a word from the words around it, how to read long technical phrases in **chunks**, and the small words in a document that change everything.
- **Tomorrow:** **reading technical documents**: READMEs, documentation, and how a **CVE**, a **CVSS score** and a **security advisory** are written.

## Our story: Twenty seconds (English, Chapter 41)

On Thursday morning, Marta put two sheets of paper on Bilal's desk, face down, and a timer next to them.

"Our VPN vendor published a security advisory last night," she said. "We use their SecureLink server. When I turn these over, you have **two minutes**. Then I'll ask you one question."

She turned them over and started the timer.

> ***Quillon Security Advisory QSA-2026-03: Authentication bypass in Quillon SecureLink Server***

Bilal started at the top and read every word, as he'd been taught at school, carefully, one sentence after another. The first paragraph was about the history of the product. The second explained what *authentication* meant. The third had a sentence with forty-one words in it, which he read three times. He looked up a word in his head (*circumvent*), couldn't find it, and read the sentence a fourth time.

The timer rang. He was halfway down the first page.

"Are we affected?" said Marta.

Bilal opened his mouth. Then he closed it.

"I don't know," he said. "I didn't get to that part."

Marta took the paper. She didn't start at the top. Her eyes went to the title, then jumped down the page to a small table, then to a heading on the second page, then back to the table. She tapped the table with her pen.

"*Affected versions: 9.0 through 9.4.1. Fixed in 9.4.2.* We run 9.4.2. We upgraded in February." Her pen moved to the heading on page two. "*Workarounds: none required for fixed versions.*" She put the paper down. "We're not affected. Twenty seconds."

"But you didn't **read** it," said Bilal.

"I read the parts that answer my question," said Marta. "If the answer had been *yes*, I'd have read the rest, every word, slowly, twice." She sat down on the edge of his desk. "You read the way school taught you. Start at the top, read every word, understand everything, then answer. That works for a novel. It doesn't work for a SOC. Every morning, there are twenty advisories, two hundred alerts, fifty emails and a new blog post about a new attack. If you read every word of everything, you'll still be reading at lunch, and the one line that matters will be at the bottom of page two."

"So how do you read?"

"Three different ways," said Marta. "And the first skill is knowing which one you need **before** you start."

> **Big question for you:** At school, reading every word carefully was a sign of a good student. At work, Marta says it can be a mistake. Is "not reading everything" lazy, or is it a skill? When is it dangerous to skim? And how do you decide which parts deserve your full attention?

---

## Today's goals

By the end of today, you will be able to:

1. Choose the right **way of reading** for your purpose: skim, scan, or read in detail.
2. **Skim** a page in under a minute to find what it's about and whether it matters to you.
3. **Scan** a document to find one fact quickly: a version, a date, a number, a name.
4. **Guess** the meaning of an unknown word from its context, using five clues.
5. Read long technical phrases in **chunks**, and find the **head noun** in a noun stack.
6. Notice the **small, dangerous words** that change the meaning of a sentence: *not, only, unless, except, through, before, all, default*.

---

## Part 1: Three ways to read

| Way | Question you're asking | Speed | Example at work |
|---|---|---|---|
| **Skimming**[N1] | *What is this about? Does it matter to me?* | Very fast: 30 to 60 seconds a page | A new advisory arrives. Is it about something we use? |
| **Scanning**[N2] | *Where is the one fact I need?* | Very fast: you ignore almost everything | Which versions are affected? What's the CVSS score? When was it published? |
| **Detailed reading** | *What exactly does this say, and what does it mean for us?* | Slow: every word, sometimes twice | We **are** affected. What exactly is the problem? What must we do, and how? |

**The rule:** **Skim first, always.** Then **scan** for the facts you need. Then read in **detail** only the parts that matter. Most professionals read this way, even in their first language.

> 💭 **Pause and think:** You already skim and scan in Urdu or Pashto without thinking: a newspaper, a cricket score, a WhatsApp group with 200 messages. You don't read every message. Your eyes jump to the names you care about, the numbers, the words that look urgent. The skill isn't new. You're just moving it into English. What stops you from doing it in English? (For most learners, the answer is **fear**: *if I don't read every word, I'll miss something.* Today's lesson is how to skip safely.)

---

## Part 2: Skimming: what is this about?

When you skim, you read **only** the parts of the page that carry the most meaning. In technical writing, that's usually:

1. **The title** (and any subtitle)
2. **The first paragraph**, or the summary (often called *Summary*, *Overview*, *Abstract* or *TL;DR*[N3])
3. **Headings** and **subheadings**
4. **The first sentence of each paragraph** (in good writing, it tells you what the paragraph is about)
5. **Anything visually different:** **bold**, tables, lists, boxes, warnings, `code`
6. **The last paragraph** (often a conclusion or a recommendation)

After skimming, you should be able to answer three questions:

- **What** is it about? (in one sentence)
- **Who** is it for? (developers? administrators? managers? everyone?)
- **Does it matter to me?** (yes / no / maybe: read more)

### Try it: skim this in 30 seconds

> ***Patch Tuesday: March 2026 summary***
>
> *This month's updates fix 64 vulnerabilities across Windows, Office and Exchange Server. Two are already being exploited.*
>
> ***Actively exploited***
> *The most urgent fix is for a privilege escalation flaw in the Windows kernel, which attackers are using to gain SYSTEM rights after an initial compromise. The second is a remote code execution bug in Exchange Server that requires no authentication.*
>
> ***Other important fixes***
> *Microsoft also fixed eleven critical bugs in Office, most of which require a user to open a malicious file. Administrators should test these updates before rolling them out widely.*
>
> ***What to do***
> *Patch Exchange servers and Windows endpoints first, within 48 hours if possible. Office updates can follow the normal monthly cycle.*

**Without reading again:** What is it about? Who is it for? Does it matter to a company that uses Exchange Server? (Answers in [Answers.md](Answers.md), Day 1.)

---

## Part 3: Scanning: where is the one fact?

When you scan, you **know what you're looking for**, and you ignore everything else. Your eyes move fast down the page, looking for a **shape**, not reading words.

| You're looking for... | Your eyes look for... |
|---|---|
| a version | numbers with dots: `9.4.1`, `2.15.0` |
| a date | numbers and month names: *3 February*, `2026-03-12` |
| a score | `7.5`, `CVSS`, *Critical*, *High* |
| a name | **Capital Letters**: products, companies, people |
| an IP or a file | `198.51.100.23`, `.exe`, `C:\`, `/etc/` |
| an action | *must, should, upgrade, apply, disable, restart* |

### Use the search, and think in synonyms

On a screen, use **Ctrl+F** (or **Cmd+F** on a Mac). But advisories don't all use the same words, so search for **several**:

| Idea | Words you might find |
|---|---|
| affected | *affected, vulnerable, impacted, susceptible, exposed* |
| fixed | *fixed, patched, resolved, remediated, addressed, corrected* |
| temporary fix | *workaround, mitigation, interim measure, compensating control* |
| exploited | *exploited in the wild, actively exploited, under active attack, known exploited* |
| attacker | *attacker, threat actor, adversary, malicious user, remote user* |

**Learn these lists.** They're some of the most useful words in security English, and you'll see every one of them in the next few weeks.

---

## Part 4: Guessing words from context

You'll **always** meet words you don't know, even at C1 level, even in your first language. A good reader doesn't stop at every one. They **guess**, keep reading, and check later only if the word really matters.

**Context**[N4] means the words around the word. They give you five kinds of clue:

| Clue | How it helps | Example |
|---|---|---|
| **1. A definition** | The writer explains it: *that is, i.e., which means, in other words, or*, dashes, brackets | *The attacker **exfiltrated** the data, **that is**, copied it out of the network to a server he controlled.* |
| **2. An example** | *such as, for example, e.g., like, including* | *Use a **hardware token**, **such as** a YubiKey.* |
| **3. A contrast** | *but, however, unlike, whereas, instead of* | *The first attack was **noisy**, **but** the second was quiet and hard to detect.* (noisy = easy to notice) |
| **4. The word's parts** | prefixes and suffixes | ***un**patch**ed*** = not patched; ***mis**configured* = configured wrongly; ***de**crypt*; *pass**less***; ***pre**-auth*** = before login; *exploit**able*** = can be exploited |
| **5. The word's job** | Is it a noun, verb, adjective? (Week 1!) That's half the meaning. | *The attacker **circumvented** the login.* → a past verb; something the attacker did **to** the login; probably *avoided* or *got around* |

### The guessing method

1. **Don't stop.** Read to the end of the sentence, and the next one.
2. **Ask:** What kind of word is it? Is it positive or negative? What could fit here?
3. **Guess** in your own words. It doesn't need to be exact.
4. **Decide:** Does this word matter for my question? If **no**: keep reading. If **yes**: check it in a learner's dictionary, and write it in your vocabulary notebook.

**Prefixes to know** (they're everywhere in security): ***un-*** (not), ***in- / im- / il- / ir-*** (not: *insecure, improper, illegal, irregular*), ***mis-*** (wrongly), ***re-*** (again), ***de-*** (remove, reverse), ***pre-*** (before), ***post-*** (after), ***over-*** (too much: *over-read, overflow*), ***under-*** (too little), ***anti-*** (against), ***multi-*** (many), ***non-*** (not).

---

## Part 5: Reading in chunks; noun stacks

Slow readers read **word by word**. Fast readers read **chunk by chunk**: groups of words that belong together.

> *An attacker / who can control log messages / can execute arbitrary code / on the affected server.*

Four chunks, four ideas. Your eyes stop four times, not seventeen.

**Chunks usually end** before a verb, before *who / which / that*, before a preposition phrase (*on the server, via email*), and at commas.

### Noun stacks: read from the right

Technical English loves **noun stacks**[N5]: three, four or five nouns in a row. In Urdu and Pashto, the order is often different, so they can be confusing. The trick: **the last noun is the head**. Read from the **right**, then add the others.

| Noun stack | Head (last noun) | Meaning |
|---|---|---|
| *password reset page* | **page** | a page for resetting passwords |
| *VPN client certificate* | **certificate** | a certificate used by the VPN client |
| *remote code execution vulnerability* | **vulnerability** | a vulnerability that allows code to be executed remotely |
| *default administrator account password* | **password** | the password of the account that is the default administrator |
| *Windows kernel privilege escalation flaw* | **flaw** | a flaw in the Windows kernel that allows privilege escalation |

This is exactly the **head noun** from Week 7 (*The list of users **is***). Same idea: find the most important noun, and everything else describes it.

---

## Part 6: The small words that change everything

In security documents, some small words change the whole meaning of a sentence. **Never skim past them.** When you see one, slow down and read the sentence twice.

| Word | Why it's dangerous | Example |
|---|---|---|
| ***not / no / never*** | reverses the meaning | *This update does **not** fix CVE-2026-1234.* |
| ***only*** | limits it | *The bug can **only** be exploited by authenticated users.* |
| ***unless / except*** | creates an exception | *All versions are affected **except** 9.4.2.* / ***Unless** MFA is enabled, the account is at risk.* |
| ***if / when*** | a condition: is it true for **us**? | *Systems are vulnerable **if** the web interface is exposed to the internet.* |
| ***before / prior to / through / up to*** | version ranges | *versions **prior to** 9.4.2* (9.4.2 is safe) vs. *versions 9.0 **through** 9.4.2* (9.4.2 is **affected**!) |
| ***all / any / some*** | how many | ***all** supported versions* vs. ***some** configurations* |
| ***default / by default*** | true unless someone changed it | *The feature is enabled **by default**.* (So it's probably on, on our servers.) |
| ***however / but / although*** | the important part often comes **after** | *The patch fixes the bug. **However**, it also disables legacy login.* |

> 💭 **Pause and think:** Week 7's story: Nadia waited 15 minutes because of *in* instead of *within*. Tomorrow's story is about a version range and the word *through*. In code, a single character (`<` or `<=`) can decide whether a system is safe. In advisories, a single word can decide whether **you** are. Which of the words in this table would you most likely skim past when you're tired? Write it on your grammar card.

---

## Summary (read twice)

- **Three ways to read:** **skim** (what is it, does it matter?), **scan** (find one fact), **detailed** (understand exactly). **Skim first, always.**
- **Skim:** title → summary → headings → first sentences → bold, tables, boxes → last paragraph.
- **Scan:** know your target; look for its **shape** (numbers, capitals, dots); use Ctrl+F with **synonyms** (*affected / vulnerable / impacted; fixed / patched / remediated; workaround / mitigation*).
- **Guess from context:** definitions, examples, contrasts, word parts (*un-, mis-, de-, pre-, -able*), and the word's job. Don't stop; guess; decide if it matters.
- **Read in chunks**, not words. **Noun stacks:** the last noun is the head; read from the right.
- **Slow down** for *not, only, unless, except, if, through, prior to, all, default, however*.

---

## Checklist: tick when done

- [ ] Wrote the three ways of reading in my notebook, with a work example for each.
- [ ] Skimmed the Patch Tuesday text in 30 seconds and answered the three questions.
- [ ] Learned the synonym lists for *affected, fixed, workaround, exploited, attacker*.
- [ ] Guessed five words from context using the five clues.
- [ ] Explained three noun stacks by reading from the right.
- [ ] Added the "dangerous small words" to my grammar card.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Read with a question.** Before you read anything at work, write (or think) **one question**: *Are we affected? What changed? What does Dan want from me? When is the deadline?* A question tells your eyes what to look for, and tells you when you can **stop**. Reading without a question is like running a search with no search term: you get everything, and you can't find anything.

## Study tip

**One security news article a day, three ways.** Choose an article from a security news site (for example, BleepingComputer, The Record, or the NCSC news page). **Skim** it in one minute and write one sentence: what it's about. **Scan** it for three facts: a product, a number, a date. Then **read one paragraph in detail**, and guess every unknown word before you check it. Ten minutes a day. In a month, your reading speed will be noticeably faster.

---

## Revision questions

1. Which way of reading (skim, scan, or detailed) do you need? (a) *Is this advisory about a product we use?* (b) *What's the CVSS score?* (c) *We're affected. What exactly must we do?*
2. List **five** parts of a page that you read when you skim.
3. Write **three** synonyms for each: (a) *affected* (b) *fixed* (c) *workaround*.
4. Guess the meaning from context: (a) *The malware was **dormant** for six months: it did nothing, and then it suddenly woke up.* (b) *Unlike the old system, which was **monolithic**, the new one is made of small, separate services.* (c) *The configuration was **unencrypted**.*
5. What is the head noun, and what does the stack mean? (a) *firewall rule review* (b) *user account lockout policy*
6. Which version is safe? (a) *Affected: versions prior to 3.2.1.* Is 3.2.1 safe? (b) *Affected: versions 3.0 through 3.2.1.* Is 3.2.1 safe?
7. Find the word that changes the meaning, and explain: *The bug can only be exploited if the admin interface is exposed to the internet, which is not the default configuration.*

## Homework

1. **Three advisories.** Find three real security advisories or news articles from this week. For each, skim it in one minute, and write: *What? Who for? Does it matter to a company like Northstar?*
2. **Ten words.** From those three texts, choose ten words you didn't know. Guess each one from context **first**, write your guess, then check it in a learner's dictionary. How many guesses were close?
3. **Say it.** Record a 30-second spoken summary of one advisory: *This is about... It affects... The most important thing is...*

---

## Connections: how today links to everything else

- **Week 1:** word classes and word families. Clue 5 (the word's job) and clue 4 (word parts) come straight from there.
- **Week 7:** the head noun, and *in* vs *within*. Noun stacks and dangerous small words use the same eyes.
- **Tomorrow:** reading technical documents: READMEs, CVEs, CVSS scores and advisories, using today's skills.
- **Week 15:** summaries and sources. To summarise a text, you have to read it well first.
- **Your degree:** academic papers are long. Skim the abstract, headings and conclusion first; then decide which sections to read in detail.

## End of English, Chapter 41

Marta gave Bilal three more advisories that morning, one at a time, each with the timer.

The first: a printer vendor. **Skim:** printers. Do we use them? No: different brand. *Not relevant.* Eighteen seconds.

The second: a browser update. **Skim:** Chrome. Everyone uses it. **Scan:** fixed version, *122.0.6261.94*. Is it *actively exploited*? He searched for *exploited*. *"Google is aware that an exploit for CVE-... exists in the wild."* He looked up. "We need to push this today."

"Why?" said Marta.

"*In the wild.* It means attackers are already using it."

"Good. Fifty seconds."

The third took him four minutes, because it was about something they **did** use, and he read the affected section in detail, twice, as Marta had said. At the end, he wrote one line on a sticky note: ***Affected: yes. Fix: upgrade to 5.1.3. Workaround: disable the guest portal. Urgent: no (not exploited).***

Marta read it. Then she took the old yellow sticky note from the first page of his new notebook (***SORRY, COULD YOU SAY THAT AGAIN?***) and stuck the new one underneath it.

"First one: you couldn't understand people," she said. "This one: you can understand documents. That's Part 2."

---

## A word for you before you sleep

Today, you learned that good readers don't read everything. They read with a **question**, they skim first, they scan for facts, and they slow down only where it matters. And when they meet a word they don't know, they don't panic: they guess, and they keep going. These are the habits that let a professional read twenty advisories before lunch. Tomorrow, you'll use them on the documents that every security professional reads: CVEs and advisories.

---

## Notes (hard words explained)

- **[N1] Skim:** to read something quickly to get the general idea, without reading every word.
- **[N2] Scan:** to look quickly through a text to find one particular piece of information. (Yes: the same word as a **network scan**. Same idea: looking quickly through many things for one thing.)
- **[N3] TL;DR:** "too long; didn't read": a very short summary at the top or bottom of a long text. Informal, but common in tech.
- **[N4] Context:** the words, sentences or situation around something, which help you understand it.
- **[N5] Noun stack:** a group of nouns next to each other, where the first nouns describe the last one: *password reset page*. Very common in technical English.
