# English Week 9, Day 5: Quiz and Revision

**Type:** Revision + quiz
**Time:** about 1 hour
**You need:** your English notebook, your vocabulary notebook, a pen, a pen of a different colour, a timer. **No dictionary and no translator during the quiz.**

---

## Yesterday, today, tomorrow

- **Yesterday:** 20 exercises. Bilal got 19/20 (*7.3.0 and earlier*: his eyes slipped past *and earlier*, three days after Ferrowave). Ayesha found the most important sentence in her feedback, after ***however***.
- **Today:** revise the week, a 30-minute quiz, then mark it.
- **Next week:** **joining ideas**: linking words (*because, although, however, therefore, as a result*), relative clauses (*which, that, who, where*), punctuation (commas, colons, brackets), and how to write commands and file names inside sentences. And a workshop where you turn ten short sentences into one clear explanation.

## Our story: For the board (English, Chapter 45)

On Monday, Priya called Bilal into the glass room. She had a printout of his Ferrowave email in front of her, the one he'd sent to the whole SOC about *through*.

"The board meets on Thursday," she said. "Every quarter, I give them a security pack: ten pages. After Ferrowave, one of the directors asked a question." She read from her notebook. "*What is a CVE, and why should we care?*" She looked up. "She's a lawyer. Very clever. Not technical at all. I want one paragraph in the pack that answers her question. A hundred and fifty words, maximum. No jargon." She paused. "I'd like you to write it."

Bilal's mouth went dry. *The board.* Not July. **This** Thursday. In writing, not in person, but still: six directors would read words that he had written.

"Why me?" he said.

"Because you explained Log4Shell to a History student on Saturday," said Priya. "Marta told me. And because last week, you read an advisory wrong, and you were the one who told everyone." She closed her notebook. "People who've just learned something explain it better than people who've known it for twenty years. They remember what was hard."

He wrote it that afternoon. He read the director's question as if it were an advisory: *what exactly is she asking?* Two things: *what is it*, and *why should we care*. He wrote one sentence for the first, and three for the second. He used the receptionist idea, then took it out, because it was about one CVE, not all of them. He used a different analogy instead: a product recall for cars.

He did the four passes. He checked every *the*. He counted: 141 words.

Priya read it at her desk, while he waited. She changed one word (*fix* to *repair*, because, she said, directors think *fix* sounds like cheating at football). Then she copied it into the board pack, under the heading ***What is a CVE?***, and added, at the end, in small letters:

> *Written by Bilal Khan, Junior Analyst.*

"You don't have to put my name," said Bilal.

"I know," said Priya. "I want to."

> **Big question for you:** Priya says people who've just learned something often explain it better than experts, because they remember what was hard. Do you agree? Think of the best teacher you ever had. Did they remember what it was like not to know?

---

## Part 1: Revision (20 minutes)

### Week 9 in one page

| Day | Big idea | Remember |
|---|---|---|
| **1** | Reading skills | **Skim** (what is it? does it matter?) → **scan** (one fact) → **detailed** (only what matters). Skim: title, summary, headings, first sentences, bold/tables, last paragraph. Scan for **shapes**: versions, dates, capitals; Ctrl+F with **synonyms** (*affected / vulnerable / impacted; fixed / patched / remediated; workaround / mitigation; exploited / in the wild*). **Guess from context:** definition, example, contrast, word parts (*un-, mis-, de-, pre-, over-, -able*), the word's job. **Chunks**, not words. **Noun stacks:** last noun = head; read from the right. **Slow down** for *not, only, unless, except, if, through, prior to, all, default, however*. |
| **2** | Technical documents | **README:** overview, requirements, installation, usage, configuration, **known issues**, **changelog**. Imperatives. **Warning, Deprecated.** **Man page SYNOPSIS:** `[ ]` optional, `...` repeat, `< >` your value, `|` choose. **CVE:** ID, description, CWE, CVSS, references. **CVE sentence:** *[bug] in [component] in [product] [versions] allows [attacker] to [impact] via [method]*. *remote, unauthenticated, arbitrary code, crafted, via, bypass, escalate privileges, DoS, in the context of.* **Ranges:** *before / prior to / `<`* → that version **safe**; *through / and earlier / up to and including / `<=`* → that version **affected**. Always check the **fixed** version. **CVSS:** Low < 4, Medium < 7, High < 9, Critical 9+. AV, AC, PR, UI, S, C/I/A. **Severity ≠ risk.** **Advisory:** summary, affected, severity, impact, solution, workarounds; check the revision history. |
| **3** | Workshop: a real CVE | Log4Shell: Log4j2 2.0-beta9 through 2.15.0 (excluding 2.12.2, 2.12.3, 2.3.1); attacker who controls log messages → arbitrary code; CVSS 10.0. *Disabled by default* (2.15.0) vs *completely removed* (2.16.0). Explain for three readers: SOC (one line), developer (exact), manager (analogy, no jargon). |
| **4** | Practice | Watch for *however*. Time your skimming. |

### Quick self-test (out loud)

1. Name the three ways of reading, and when you use each.
2. What do you read when you skim? Name five parts.
3. Three synonyms each for *affected*, *fixed* and *workaround*.
4. What's the head noun of *remote access VPN client*, and what does it mean?
5. You run 4.3.1. Affected or not? *prior to 4.3.1 / 4.0 through 4.3.1 / 4.3.1 and earlier.*
6. Say the CVE sentence pattern from memory.
7. What does `AV:N/AC:L/PR:N/UI:N` mean in plain English?
8. Explain Log4Shell in 30 seconds, with no technical words.

### Your vocabulary notebook

You should have **about 180** words now. This week's key words: *skim, scan, context, noun stack, advisory, vendor, affected, remediate, mitigation, workaround, exploit (in the wild), unauthenticated, arbitrary, crafted, via, deprecated, endpoint, design flaw*. Mark each **[C]** or **[U]**.

---

## Part 2: The quiz (30 minutes)

**Rules:** no dictionary, no translator, no lessons. Timer: **30 minutes**. Total: **24 marks**.

### Part A: Multiple choice (8 marks, 1 each)

**1.** Twenty advisories arrived overnight. What should you do **first** with each one?
(a) read every word (b) skim it (c) translate it (d) forward it to Marta

**2.** *Affected: versions prior to 4.2.0.* Is **4.2.0** affected?
(a) yes (b) no (c) only on Linux (d) you can't tell

**3.** *Affected: versions 2.0 through 2.4.1.* Is **2.4.1** affected?
(a) yes (b) no (c) only if it's exposed (d) you can't tell

**4.** What is the **head noun** in *email security gateway*?
(a) email (b) security (c) gateway (d) there isn't one

**5.** A CVSS score of **8.1** is:
(a) Medium (b) High (c) Critical (d) Low

**6.** ***unauthenticated*** means:
(a) without a patch (b) without logging in (c) without the internet (d) without permission from the vendor

**7.** In a feedback letter or a report, which word most often introduces the **most important** part?
(a) *also* (b) *however* (c) *firstly* (d) *for example*

**8.** ***misconfigured*** means:
(a) configured again (b) not configured (c) configured wrongly (d) configured before

### Part B: Short answers (10 marks, 2 each)

**9.** Write **two** synonyms for ***fixed*** and **two** for ***affected***. (½ each)

**10.** Guess the meaning of the **bold** word. (1 each)
(a) *The file was **quarantined**: the antivirus moved it to a safe place where it can't run.*
(b) *Unlike the noisy first attack, the second one was **stealthy**.*

**11.** You run version **3.1.0**. Affected: **yes** or **no**? (½ each)
(a) *versions before 3.1.0* (b) *3.0 through 3.1.0* (c) *3.1.0 and earlier* (d) *`< 3.1.1`*

**12.** Read this (invented) CVE description, and write: (a) the **versions** (b) the **attacker** (c) the **impact** (d) the **method**. (½ each)
> *A buffer overflow in the PDF parser of ReadRight Viewer before 8.2 allows remote attackers to execute arbitrary code via a crafted PDF file.*

**13.** Explain each part of the CVSS vector in plain English. (½ each)
(a) `AV:N` (b) `PR:N` (c) `UI:R` (d) `C:H`

### Part C: Read and explain (6 marks)

**14.** Read this (invented) advisory. Northstar runs **Helmsby Remote Gateway 6.4.0**, which staff use to work from home.

> ***Helmsby Security Advisory HSA-2026-02***
> ***Summary:** A vulnerability in the login page of Helmsby Remote Gateway allows unauthenticated remote attackers to bypass multi-factor authentication.*
> ***Affected versions:** 6.0 through 6.4.0.*
> ***Fixed version:** 6.4.1.*
> ***Severity:** CVSS 3.1 8.8 (High).*
> ***Workaround:** None.*
> ***Exploitation:** There is no evidence of exploitation at this time.*

(a) Write the **one-line note** for the SOC: ***Affected... Fix... Workaround... Urgent...*** (**2 marks**)
(b) Explain it to **Priya** in **60 to 80 words**: what the problem is, whether we're affected, how urgent it is, and what we're going to do. Plain English, the most important thing first, careful promises. (**4 marks**)

Marking for (b): **1** most important thing first; **1** correct facts (affected, fixed version, no workaround, not exploited **yet**); **1** plain English, right for Priya; **1** correct grammar and small words, careful promise.

---

## Part 3: Mark it (10 minutes)

1. Open [Answers.md](Answers.md), section **Day 5: Quiz answers**.
2. Mark in a different colour. Use the marking points honestly for Part C.
3. Your mark out of 24 × 20 ÷ 24 = your mark out of 20. Write it in [PROGRESS.md](../PROGRESS.md).

| Mark /20 | What to do |
|---|---|
| 17 to 20 | Go on to Week 10. |
| 13 to 16 | Go on, and decode one CVE a day next week (Day 2 study tip). |
| 10 to 12 | Repeat Day 2, Parts 2 to 4, and the Day 4 exercises you got wrong. |
| under 10 | Repeat the week. Reading advisories is one of the most important things you'll do in your career. |

## Part 4: Close the week

1. **Top mistakes:** update "My top 10 mistakes". Is a version range on it? Put ***through / and earlier = included*** on your grammar card.
2. **Words:** count and write the number.
3. **Recording:** Week 9: your Log4Shell explanation (Day 3, Task 4).
4. **One sentence:** the most important thing you've learned this week.
5. **Your analogies page:** add at least two analogies from this week (the receptionist; the product recall).

## Checklist: tick when done

- [ ] Did the revision and self-test out loud.
- [ ] Reviewed my vocabulary notebook.
- [ ] Did the quiz in 30 minutes, with no help.
- [ ] Marked it and wrote my mark in PROGRESS.md.
- [ ] Updated my top mistakes, word count and recordings.
- [ ] Added two analogies to my analogies page.

## Skill tip

**Answer the question that was asked.** The director asked *what is a CVE* and *why should we care*. Two questions, so Bilal's answer had two parts, in that order. Before you reply to any question at work (an email, a ticket, a manager in the corridor), read it like an advisory: *What exactly are they asking? How many questions are there?* Then answer each one, in order. It sounds obvious. Most people don't do it.

## Study tip

**Read one advisory a week, all the way.** This week, you practised skimming and scanning. But once a week, choose **one** real advisory (for example, from the NCSC, CISA, Microsoft or Apache) and read it **completely**, in detail, with a dictionary. Write down every new word. Skimming is a skill you use every day; detailed reading is the skill that teaches you the words you'll skim tomorrow.

---

## Connections: how today links to everything else

- **Week 10:** joining ideas. Bilal's board paragraph needed *because*, *so*, *however* and *which*. Next week, you'll learn to write paragraphs like it.
- **Week 12:** plain English. The director's question is a plain-English challenge: no jargon, short sentences, the reader first.
- **Week 15:** summaries and sources: reading something long, and writing it short, in your own words.
- **Week 20:** presentations to the board. Bilal's first words for the board were written, not spoken. In July, they'll be spoken.

## End of English, Chapter 45

This is the paragraph that went into the board pack on Thursday.

> ***What is a CVE?***
>
> *A CVE is a public ID number, like CVE-2021-44228, that the security community gives to a weakness in a piece of software once it has been discovered. It works rather like a product recall for cars: it lets every company in the world know that a specific model has a specific problem, and how to repair it.*
>
> *We care for three reasons. First, attackers read the same public lists that we do, and they often start attacking within days. Second, many CVEs affect software that we use, sometimes without knowing it. Third, the information is very precise, so one small misreading can lead to the wrong decision, as we nearly experienced with our file transfer system this month. For this reason, the security team now checks every new CVE against the exact versions that we run.*
>
> *Written by Bilal Khan, Junior Analyst.*

On Friday, Priya forwarded him an email from the director. One line.

> *Thank you: this is the first time I've understood what a CVE is. Who is Bilal?*

Bilal read it five times. Then he sent it to Ayesha, with no explanation.

She replied in less than a minute.

> *A director doesn't know you? You need to be more famous.*

And then:

> *In July, she will know.*

---

## A word for you before you sleep

This week, you learned to read like a security professional: fast where you can, slow where you must, with a question in your head, and with your eyes trained on the small words that change everything. You read two of the most famous vulnerabilities in history in their original words. And in the story, Bilal's English reached the board for the first time. Next week, you'll learn to join your sentences together, so that your writing flows like his board paragraph.

---

## Notes (hard words explained)

- **Board pack:** the set of documents that directors read before a board meeting.
- **Product recall:** when a company asks customers to return or repair a product because it has a fault, often a safety problem.
