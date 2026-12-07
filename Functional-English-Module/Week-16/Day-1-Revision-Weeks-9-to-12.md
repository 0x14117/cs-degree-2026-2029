# English Week 16, Day 1: Midterm Revision, Part A (Weeks 9 to 12)

**Type:** Revision
**Time:** about 1 hour 30 minutes
**You need:** your English notebook (all of Part 2), your vocabulary notebook, your "My top 10 mistakes" page, your grammar card, your three-mistake sticky note, the Day 5 page of Weeks 9 to 12

---

## Welcome to midterm week

No new topics this week. Part 2 was seven weeks of **working English**: reading technical documents, joining ideas, the passive and conditionals, paragraphs and plain English, emails and chat, bug reports and disclosure, summaries and sources. This week, you'll pull them together. Today: Weeks 9 to 12. Tomorrow: Weeks 13 to 15. Then a full practice paper, then the real midterm, then a day to mark it and plan Part 3.

**This midterm is harder than the Part 1 midterm.** Part 1 tested grammar in sentences. Part 2 tests whether you can **use** English to do a job: read an advisory accurately, fix a confusing paragraph, write to a real reader, and **say** something clearly in 30 seconds. There's a speaking section this time.

## Yesterday, today, tomorrow

- **Last week:** summaries and sources: the five steps, reporting verbs, keeping the certainty, paraphrase vs patchwriting, quotes, Harvard, plagiarism, and honest AI. Bilal found two different payment limits on page 4 and page 19, and reported them instead of choosing. Marta: *"The dangerous one is sure."*
- **Today:** revise Weeks 9 to 12.
- **Tomorrow:** revise Weeks 13 to 15, and update your **grammar card** and **writing checklist** for Part 2.

## This week's plan

| Day | What |
|---|---|
| **Day 1 (today)** | Revise Weeks 9–12: reading, technical documents, linking words, relative clauses, punctuation, the passive, conditionals, paragraphs, plain English |
| **Day 2** | Revise Weeks 13–15: emails, chat, escalation, bug reports, disclosure, summarising, sources; update your **grammar card** and **writing checklist** |
| **Day 3** | A full **practice midterm** (with answers), including the speaking section |
| **Day 4** | **The midterm** (1 hour 30 minutes + 5 minutes speaking, 50 marks) |
| **Day 5** | Mark it, understand every lost mark, and make a plan for Part 3 |

## Our story: Kev's tickets (English, Chapter 76)

On Thursday evening, after his shift, Bilal stayed at his desk with his Part 2 notebook and a pile of index cards. He was doing what he'd told Ayesha's friends to do: closing each week and writing its main ideas from memory, then checking.

Week 9 was fine. Week 10 was fine until he reached relative clauses. He wrote *The laptop which was infected was reimaged* on a card, then stopped. Commas or no commas? Was it **the** laptop (one of several), or extra information? He couldn't remember the test.

"You're still here," said Kev, coming back from the kitchen with his coat on.

"Midterm next Thursday."

Kev looked at the cards. "Want me to test you?"

Bilal was surprised. "You?"

"I'm not going to ask you about relative clauses, mate. I don't know what one is." Kev sat down and pulled his keyboard towards him. "But I know what bad English looks like in a ticket. Hang on."

He opened the SOC ticket queue, filtered it, and turned the screen towards Bilal. "Right. Real tickets. Find what's wrong with them. Go."

The first one:

> *Firewall rule was added which allowed RDP from internet, however it was removed by Ravi's team, the server was not compromised.*

Bilal read it twice. "Three problems. *Was added* by whom? That's the evasive passive: we know who, so say it. *However* with a comma, between two sentences: that's a comma splice. And it's three ideas joined by commas. It should be three sentences, or two at least."

Kev nodded slowly, as if he was checking it against something. "Next."

> *If the user would have reported it earlier we would of blocked it.*

"*Would have* after *if*. Never *will* or *would* after *if*. It's *If the user had reported it earlier*. And *would of* is *would have*: it only sounds like *of*."

"Next."

> *Investigation of the cause of the failure of the backup of FS-02 is being undertaken.*

Bilal laughed. "Hidden verbs. Noun stack. Passive with no owner. *We're investigating why the FS-02 backup failed.* Seven words instead of fourteen."

Kev looked at the screen for a long moment. Then he scrolled to the top of each ticket, where the author's name was. Bilal had already noticed. He hadn't said anything.

All three were Kev's.

"Right," said Kev. "I see what's going on here." He stood up and put on his coat. "My tickets are your homework."

"They're very good homework," said Bilal. "Each one has exactly one week's mistakes in it."

Kev stopped at the door. "Tell you what. I'll send you one bad ticket a day until your exam. From the queue. Anyone's. Not just mine." He paused. "Mostly mine."

At 07:52 the next morning, the first one arrived, with no message. Just a ticket number.

> **Big question for you:** Bilal found the mistakes in Kev's tickets quickly, but he couldn't remember the test for commas in relative clauses on his own. Why is it often easier to find mistakes in **someone else's** writing than in our own? How can you use that when you revise?

---

## How to revise (the method for this week)

For each week below:

1. **Read the summary** aloud.
2. **Cover it**, and answer the quick-fire questions **from memory**, on paper.
3. **Check** with [Answers.md](Answers.md), section **Day 1**.
4. Any question you got wrong, or weren't sure about: write it in your **weak spots** list (at the end of this page).
5. Then do the **two warm-up exercises** for that week, and check them.

> **The Part 2 golden rule:** *the right size for the reader.* Every question in this midterm asks you to think about **who** is reading, and **what** they need: not the most words, not the cleverest words, but the right ones.

---

## Week 9 summary: Reading; technical documents

- **Three speeds:** **skim** (what is it? does it matter?) → **scan** (one fact) → **detailed** (only what matters).
- **Skim:** title, summary, headings, first sentences, bold and tables, last paragraph. **Scan** for shapes: versions, dates, capitals; Ctrl+F with **synonyms** (*affected / vulnerable / impacted; fixed / patched / remediated; workaround / mitigation*).
- **Guess from context:** definition, example, contrast, word parts (*un-, mis-, de-, pre-, over-, -able*). Read in **chunks**. **Noun stacks:** read from the right (the last noun is the head).
- **Slow down** for *not, only, unless, except, if, through, prior to, all, default, however*.
- **CVE sentence:** *[bug] in [component] in [product] [versions] allows [attacker] to [impact] via [method].*
- **Version ranges:** *before / prior to / <* → that version is **safe**; *through / up to and including / <=* → that version is **affected**. Always find the **fixed** version.
- **CVSS:** Low < 4, Medium < 7, High < 9, Critical 9+. **Severity ≠ risk.**

### Quick-fire

1. What are the three reading speeds? Which do you use to find one version number?
2. *Versions prior to 4.2.1 are affected.* Is 4.2.1 affected?
3. *Versions 2.0 through 2.6 are affected.* Is 2.6 affected?
4. Read this noun stack from the right: *remote access gateway authentication bypass*. What is it?
5. Name five "slow down" words.
6. A vulnerability has CVSS 9.8, but the affected system is not connected to any network. Is the **risk** to you critical? Why?

### Warm-up exercises

**W1.** Guess the meaning of each **bold** word from context, and say which clue helped (definition, example, contrast, word parts).
(a) *The old protocol is **deprecated**: it still works, but it will be removed in the next version, so don't use it in new code.*
(b) *Unlike the noisy brute-force attacks we usually see, this one was **stealthy**: one attempt every few hours.*
(c) *The file was **misconfigured**, so the server ignored the password rule.*

**W2.** Write a **CVE sentence** from these facts: *SQL injection; the search function; Northwind HelpDesk; versions 5.0 to 5.3.1; an authenticated user; read the whole database; a crafted search query.*

---

## Week 10 summary: Joining ideas

- **Seven jobs of linking words:** addition, contrast, cause, result, condition, purpose, example.
- **Three types:** **joining words** (*and, but, or, so*: comma before, in a long sentence); **clause words** (*because, although, if, unless, when, whereas, so that*: comma after the clause only if it comes first); **sentence connectors** (*however, therefore, as a result, in addition, for example*: full stop or semicolon before, comma after).
- **Classic mistakes:** ❌ *although... but*; ❌ *because... so*; ❌ *because of* + a sentence; ❌ *despite of*; ❌ *however* between two sentences with only a comma (**comma splice**).
- **Relative clauses:** *who* (people), *which* (things), *that* (both, defining only), *whose*, *where*. **Defining** (no commas: tells you **which one**) vs **non-defining** (commas: extra information about the only one, or all of them). **Cover test:** cover the clause. Do you still know which one? Then it's non-defining: commas.
- **Punctuation:** colon (explains or lists), semicolon (two equal sentences), brackets, apostrophes (*it's / its*, *users'*), quotation marks for exact text and button names.
- **Commands in text:** code formatting, exact text, punctuation outside the code, **warnings first**.

### Quick-fire

1. Correct: *Although the patch was installed, but the server was still vulnerable.*
2. Correct: *The scan finished, however it found nothing.*
3. *Delete the log files, which are older than 90 days.* What does this sentence tell the reader to delete? What should it say?
4. *that* or *which*? *My laptop, ____ is three years old, needs an update.*
5. *it's* or *its*? *The firewall logs every connection to ____ own file.*
6. What is the "cover test" for?

### Warm-up exercises

**W3.** Join each pair with the linking word given. Punctuate correctly.
(a) *The backup failed. The disk was full.* (**because**)
(b) *The disk was full. Nobody had checked it for a month.* (**however** → rewrite so it makes sense, or choose a better link)
(c) *We set up an alert. We will know before the disk is full next time.* (**so that**)

**W4.** Add commas only where they're needed.
(a) *Staff who use the VPN must set up MFA.*
(b) *Marta who wrote the board report checked every number.*
(c) *The laptop that was infected has been reimaged.*
(d) *FS-02 which stores HR files is backed up every night.*

---

## Week 11 summary: The passive; conditionals

- **Passive = *be* + past participle:** *is checked, was checked, has been checked, will be checked, must be checked, is being checked.* Only verbs with an object: ❌ *was happened, was occurred*.
- **Use the passive** when the **thing** is the topic, or you **don't know** who did it. **Use the active** when the reader needs to know **who** (instructions, recommendations, owners).
- **Honest passive** (*I don't know who*) vs **evasive passive** (*Mistakes were made*: *I won't tell you who*). Ask: ***By whom? What exactly?***
- **Conditionals:** **zero** (*if* + present, present: how things work); **first** (*if* + present, *will / can / may*: real possibility); **second** (*if* + past, *would / could*: **the if part is not true**); **third** (*if* + past perfect, *would have* + past participle: the past, imagined).
- **Never *will* or *would* after *if*.** ***unless*** = *if not* (no extra *not*). *in case* (be ready **before**), *as long as*, *even if*, *otherwise*.
- **Cause, condition, effect, fix:** how to explain a vulnerability. **The condition decides the panic level.**

### Quick-fire

1. Make passive: *Someone stole the laptop from the car.*
2. What's wrong? *The incident was happened at 03:00.*
3. Is this honest or evasive? *The firewall rule was added on 31 March by an admin account.* What question would you ask?
4. Correct: *If the attacker will get the password, he can log in.*
5. Kev says *If we had a WAF, this wouldn't happen*. But Northstar **has** a WAF, in monitor mode. What's wrong with his sentence?
6. Correct: *Unless you don't have MFA, you can log in from home.*

### Warm-up exercises

**W5.** Active or passive? Choose, and write the sentence.
(a) A recommendation in a report: *(the IT team / remove / the old accounts / by 30 June)*
(b) A timeline entry: *(the phishing email / send / to 40 staff / at 09:12)*, and you don't know who sent it.
(c) An instruction for all staff: *(you / lock / your screen / when you leave your desk)*

**W6.** Write one sentence for each:
(a) a **first** conditional about a risk if a patch isn't installed;
(b) a **second** conditional about something imaginary (not true now);
(c) a sentence with ***in case***;
(d) a sentence with ***unless***.

---

## Week 12 summary: The paragraph; plain English

- **One paragraph, one idea.** New idea, time, system or stage → new paragraph. Not a wall, not confetti.
- **Topic sentence** = topic + **controlling idea** (a point, not an announcement). **BLUF** at work: bottom line up front.
- **Support:** evidence, explanation, example, detail, consequence, in one clear order. **Unity test.** A closing sentence only if it adds something (*so what*, recommendation, link).
- **Coherence:** linking words, repeated key words, *this + noun*, **old → new information**.
- **PEEL** (point, evidence, explanation, link) for essays. **The highlighter test.**
- **Plain English:** clear **the first time** for **this** reader. **The Graham test.** Short words (*use, start, help, get, about, before*). **Hidden verbs** → real verbs (*carry out an investigation* → *investigate*). Active voice for actions. Cut waste. Explain or replace jargon. Exact numbers; dates like *27 April 2026*; sentences 15 to 20 words on average; split at 25+. Lists: introduced, parallel, numbered for steps.
- **Ten-point diagnosis** before you rewrite. **Never lose a fact.**

### Quick-fire

1. What's a **controlling idea**? Give a topic sentence with one.
2. What does **BLUF** mean?
3. Make the hidden verb a real verb: *We performed an analysis of the logs.*
4. Plain English for: *utilise, commence, in order to, prior to, a number of*.
5. What's the **unity test**?
6. *This month was a busy month for the SOC.* Why is this a weak topic sentence?

### Warm-up exercises

**W7.** Rewrite in plain English (**under 25 words**), keeping every fact:
> *It should be noted that, prior to the commencement of the migration of the email system, which is scheduled for 14 July 2026, it is a requirement that all members of staff perform a verification of their MFA configuration.*

**W8.** Write a **topic sentence** (with a controlling idea) for a paragraph that contains these facts: *phishing reports rose from 43 in March to 211 in April; the Report Phishing button went live on 30 March; Graham reported a gift-card fraud attempt in the first week.*

---

## Your weak spots list

At the end of today, write a list in your notebook: **every** quick-fire question or warm-up you got wrong or weren't sure about, with its week. Then compare it with your three-mistake sticky note and "My top 10 mistakes". Are the same things there?

| Week | What I got wrong | On my top 10 already? |
|---|---|---|
| | | |

Tomorrow evening, redo every item, and cross off the ones you now get right.

> 💭 **Pause and think:** In Part 1, you learned to build correct sentences. In Weeks 9 to 12, you learned what to **do** with them: read them accurately, join them so the arrows are clear, choose active or passive honestly, and put them into paragraphs that a busy reader understands the first time. A sentence can be perfectly correct and still fail its reader. Which do you think is harder to fix: a grammar mistake, or a sentence that's correct but unclear? Which one would Graham notice?

---

## Checklist: tick when done

- [ ] Read each week's summary aloud.
- [ ] Answered all 24 quick-fire questions from memory, then checked them.
- [ ] Did the 8 warm-up exercises, and checked them.
- [ ] Wrote my weak spots list, and compared it with my top 10 mistakes.
- [ ] Found the mistakes in three real pieces of writing by someone else (a ticket, an email, a notice).

## Skill tip

**Revise with other people's mistakes.** Like Bilal with Kev's tickets: find real writing (tickets, emails, notices on your university's website, the instructions on a product) and look for this term's mistakes in them: comma splices, *would* after *if*, evasive passives, hidden verbs, walls of text. It's easier to see mistakes in someone else's writing, and every one you find trains your eyes for your own.

## Study tip

**Write one index card per week.** For each of Weeks 9 to 15, close your notes and write the week's main ideas on one index card, from memory. Then open the notes and add, in a different colour, what you forgot. The cards are your revision for the next three days: read them on the bus, in the queue, before you sleep. The different-colour parts are your weak spots.

---

## Connections: how today links to everything else

- **Week 8:** the Part 1 midterm. The same method: summary, cover, quick-fire, weak spots.
- **Week 15:** summarising: you're summarising your own course.
- **Tomorrow:** Weeks 13 to 15, and your Part 2 grammar card.
- **Your degree:** end-of-semester exams use the same skills: read the question exactly, plan your time, write for the marker.

## End of English, Chapter 76

The ticket Kev sent at 07:52 was from Nadia, on nights:

> *At 02:14 alert received regarding the possible exfiltration of data from FIN-LT-022, investigation was carried out and it was determined that the alert was a false positive which was caused by a backup job.*

Bilal wrote his version on an index card on the bus:

> *02:14: alert for possible data theft from FIN-LT-022. I investigated: it was a false positive, caused by the nightly backup job.*

Two sentences. A time first, like a timeline. *I investigated* instead of *investigation was carried out*. A colon to explain. No *which was caused*.

At work, he showed it to Kev, who read both versions.

"Hers is longer," said Kev.

"Hers has three hidden verbs and a comma splice."

"Mine had more." Kev looked at the card again. "Do you know what's annoying? I can **see** it now. I read her ticket this morning and thought: *investigation was carried out*. By whom? It's like a song you can't get out of your head."

"That's Week 11," said Bilal.

"Don't," said Kev. "Just don't."

---

## A word for you before you sleep

Today you went back over the first half of Part 2: reading technical documents accurately, joining ideas, the passive and conditionals, paragraphs and plain English. Some of it felt easy now, and that's because you've used it, at work and in your writing, for weeks. Some of it didn't, and that's your weak spots list: the most useful page you wrote today. Tomorrow, the second half. You're further along than you think.

---

## Notes (hard words explained)

- **Index card:** a small piece of stiff paper, often used for notes and revision.
- **Comma splice:** two complete sentences joined only by a comma (*The scan finished, however it found nothing.*). Use a full stop or a semicolon instead.
- **Monitor mode:** a setting where a security tool (like a WAF) only watches and logs, and doesn't block anything.
- **Reimage:** to erase a computer completely and install a clean, standard copy of the operating system.
- **False positive:** an alert for something that turns out to be harmless.
