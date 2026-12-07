# English Week 15, Day 1: Summarising: The Main Idea, Shorter

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two highlighters (or pens of different colours), one long article or report about security (a news feature, a blog post from the NCSC, a vendor's threat report: anything over 1,000 words)

---

## Yesterday, today, tomorrow

- **Last week:** **bug reports and responsible disclosure**: Dan's four questions, steps to reproduce, expected and actual, severity vs priority, the "don't" list, `security.txt`, *what I did and didn't do*, and a neutral tone. Bilal got 20/20 for the first time, and Kev got his first bug bounty reward in fifteen years.
- **Today:** **summarising**: how to read something long and write something short that keeps the **main ideas**, in **your own words**, accurately. The one-sentence summary, the TL;DR, and the executive summary. The verbs that report what a source says.
- **Tomorrow:** **paraphrasing, quoting and citing**: using other people's words and ideas honestly, Harvard referencing, plagiarism, and the honest use of AI.

## Our story: A collage (English, Chapter 71)

On Thursday, at 09:10, Priya stopped at Bilal's desk with a thick printout under her arm.

"The **Corvel Threat Landscape Report 2026**," she said, and dropped it on his desk. It was 48 pages. "The board meets at 11. One of the directors read about it in the *Financial Times* and wants to know what it says, and whether it matters to us. I need **three sentences**. By 10:30."

She left. Bilal looked at the report. Forty-eight pages, charts, tables, case studies, a foreword by Corvel's CEO.

He did what he'd learned in Week 9: he skimmed. Title, contents, executive summary, headings, the first sentence of each section, the conclusion. In twenty minutes he knew what it was about. Then he wrote his three sentences, mostly by finding the best sentences in the executive summary and copying them, with small changes.

> *The threat landscape in 2026 continued to be characterised by an unprecedented convergence of financially motivated threat actors leveraging AI-enabled social engineering techniques. Ransomware operators increasingly pivoted towards data exfiltration-only extortion models, with a 34% year-on-year increase in such incidents across the mid-market segment. Organisations are advised to prioritise identity-centric controls and third-party risk management.*

He sent it to Marta at 10:05, as he always did now.

She came to his desk at 10:08. "This is a collage," she said.

"A what?"

"A collage. Pictures cut out of magazines and stuck on a page. These are Corvel's sentences, cut out and stuck together." She tapped the first one. "*An unprecedented convergence of financially motivated threat actors leveraging AI-enabled social engineering techniques.* Could you say that to Priya in the lift?"

"No."

"Could the director understand it?"

"No."

"Then it isn't a summary. A summary is **their** ideas in **your** words, for **your** reader." She sat on the edge of his desk. "Close the report. Don't look at it. Tell me, out loud: what are the three most important things it says?"

Bilal closed the report. He thought.

"One: criminals are using AI to make phishing emails and fake phone calls more convincing. Two: more ransomware gangs don't encrypt files any more: they just steal data and threaten to publish it. Three: Corvel says companies should focus on protecting **logins**, and on checking their **suppliers**."

"And does it matter to us?"

"Yes. We've had two supplier incidents this year: Brightfield and `vendor-remote01`. And our MFA isn't everywhere yet. StaffHub."

"Write **that**," said Marta. "Then check the numbers against the report. Then send it."

He wrote it in six minutes, with the report closed, and checked it against the report afterwards: the 34% was right; he'd forgotten that it was *in mid-sized companies*, so he added that.

> *Corvel's 2026 report says that criminals are increasingly using AI to make phishing emails and fake calls more convincing, and that more ransomware gangs now steal data and threaten to publish it, rather than encrypting files (up 34% in a year among mid-sized companies). It recommends that companies focus on protecting staff logins and checking the security of their suppliers. Both apply to us: we have had two supplier-related incidents this year, and some of our systems, such as StaffHub, still don't have MFA.*

He sent it at 10:27. Priya replied at 10:29: *Perfect. Using it as written.*

> **Big question for you:** Bilal's first summary used the report's own words and was almost impossible to understand. His second used his own words, with the report closed, and was clear. Why do you think it's so tempting to copy the original's words when we summarise? What does it mean if you **can't** say a text's main ideas without looking?

---

## Today's goals

By the end of today, you will be able to:

1. Explain what a **summary** is, and what it isn't.
2. Find the **main ideas** in a long text, and separate them from **details** and **examples**.
3. Follow a **five-step process**: read, note, close, write, check.
4. Write summaries of different lengths: the **one-sentence summary**, the **TL;DR**, and the **executive summary**.
5. Use **reporting verbs** (*says, finds, argues, warns, recommends*) accurately.
6. Keep the source's **certainty**: if it says *may*, you don't write *will*.

---

## Part 1: What a summary is

A **summary** is a **shorter** version of a text that keeps its **main ideas**, in **your own words**, **accurately**, for a particular **reader** and **purpose**.

| A summary **is** | A summary **isn't** |
|---|---|
| shorter (often 10% or less of the original) | the original with a few words removed |
| the **main** ideas | every detail, example and number |
| in your own words | a collage of copied sentences |
| accurate: nothing changed, nothing added | your opinion of the text (unless you're asked for it, separately) |
| written for a reader and a purpose | the same for everyone |

**Purpose changes everything.** The same 48-page report needs different summaries for:
- **the board**: *What does it say, and does it matter to us?* (three sentences)
- **the SOC**: *Which new attack techniques should we watch for?* (a short list)
- **a university essay**: *What evidence does it give about AI-enabled phishing?* (one paragraph, with a reference)

Before you summarise, write down **who** it's for and **what question** they need answered.

---

## Part 2: Finding the main ideas

### Where to look

You learned to skim in Week 9. For summarising, the most useful places are:
- the **title** and **subtitle**;
- the **executive summary**, **abstract** or **introduction** (but don't copy it!);
- **headings** and the **topic sentence** of each section (Week 12);
- the **conclusion** and **recommendations**;
- **signal phrases**: *The key finding is... Overall... Most importantly... In conclusion... We recommend...*

### Main idea, detail or example?

| Type | What it does | Keep it in a summary? |
|---|---|---|
| **Main idea** | the writer's central point | ✅ yes |
| **Supporting detail** | evidence, explanation, numbers | sometimes: the **one** most important number |
| **Example** | a case study, a story, an illustration | ❌ usually not |
| **Background** | history, definitions, context | ❌ usually not (unless your reader needs it) |
| **Repetition** | the same point again, in other words | ❌ never |

> **Main idea:** *Ransomware gangs are moving from encrypting files to stealing data and threatening to publish it.*
> **Supporting detail:** *These incidents rose 34% in a year among mid-sized companies.*
> **Example:** *In one case study, a Dutch logistics company received a demand for €2 million after 400 GB of customer contracts were stolen.*

In a three-sentence summary, you keep the main idea, maybe the 34%, and you leave out the Dutch company, however interesting it is.

---

## Part 3: The five-step process

| Step | What you do | Why |
|---|---|---|
| **1. Read** | Skim the whole text first. Then read the important parts carefully. | You can't summarise what you don't understand. |
| **2. Note** | Write the main ideas as **keywords**, not sentences: *AI phishing ↑ / ransomware → data theft only, +34% mid-size / recommend: identity, suppliers*. | Keywords stop you from copying sentences. |
| **3. Close** | Close the text. Put it away. | This is the most important step. |
| **4. Write** | Write the summary from your notes and your understanding, in your own words, for your reader. | Your words, your reader's language. |
| **5. Check** | Open the text again. Check every fact and number. Did you change any meaning? Add anything? Lose any important limit (*in mid-sized companies*)? | Accuracy. |

**The test of understanding:** if you can't do step 4 without looking at the text, you haven't understood it yet. Go back to step 1.

---

## Part 4: Three lengths

### The one-sentence summary

> ***[Source]*** + ***reporting verb*** + ***main point*** + (***so what***).

> *Corvel's 2026 report **finds** that criminals are using AI and data theft to make attacks more effective, and **recommends** that companies focus on protecting logins and checking their suppliers.*

### The TL;DR

**TL;DR** means *too long; didn't read*. In chat, email and online, people put a very short summary at the **top** of a long message. It's informal, but it's now common at work too.

> ***TL;DR:** the Corvel report says AI phishing and data-theft ransomware are rising. It recommends stronger login security and supplier checks. Both apply to us.*

### The executive summary

A paragraph (or half a page) at the **start** of a report, for busy readers who may read nothing else. It covers: **what** the report is about, the **main findings**, the **recommendations**, and (at work) **what it means for us**. BLUF (Week 12).

You'll write full executive summaries in **Week 17** (security reports).

---

## Part 5: The language of summarising

### Reporting verbs

When you summarise, you report what **someone else** says. Use a **reporting verb**, and choose it carefully: each one has a different meaning and strength.

| Verb | Meaning | Example |
|---|---|---|
| ***says / states*** | neutral | *The report **says** that...* |
| ***reports / finds / shows*** | based on data or research | *The survey **finds** that...* |
| ***argues / claims*** | a position the writer defends (*claims* can suggest doubt) | *The author **argues** that MFA alone isn't enough.* |
| ***suggests*** | gently, not certain | *The data **suggests** that...* |
| ***warns*** | about a danger | *The NCSC **warns** that...* |
| ***recommends / advises*** | what to do | *Corvel **recommends** that companies...* |
| ***concludes*** | the final judgement | *The report **concludes** that...* |
| ***describes / explains*** | gives information | *The section **describes** how...* |

**Tense:** use the **present simple** for what a text says (*the report **says**, Corvel **recommends***), even if it was published last year. The text still says it.

**Grammar:** most reporting verbs take ***that*** + a sentence: *Corvel **recommends that** companies **focus**...* (After *recommend*, *suggest* and *advise* + *that*, the verb has no *-s*: *that a company **focus*** is formal; *that companies **focus*** is safest.)

### Keep the source's certainty

If the source is careful, **you** must be careful too. Changing certainty is changing meaning.

| Source says | ❌ Your summary | ✅ |
|---|---|---|
| *AI **may** increase phishing success rates.* | *AI **increases** phishing success.* | *The report **suggests** AI **may** increase...* |
| *We **estimate** about 30% of attacks...* | *30% of attacks...* | *Corvel **estimates** that about 30%...* |
| *In **our sample** of mid-sized UK companies...* | *Companies...* | *Among the mid-sized UK companies it studied...* |

### Attribute, don't adopt

A summary reports what **the source** says, not what **you** believe. Make it clear who's speaking: *According to Corvel, ... / The report argues that...* If you want to add your opinion or *so what for us*, put it in a **separate** sentence: *This is relevant to us because...*

> 💭 **Pause and think:** In some education systems, students are praised for reproducing a textbook's words exactly: it shows they've learned them. In British universities, copying the source's words into a summary is seen as **not** understanding, and, without quotation marks, as **plagiarism** (tomorrow's lesson). The same habit is a strength in one place and a weakness in another. Where did you learn to summarise? Were you asked to **repeat** or to **rewrite**?

---

## Part 6: Summaries in security work

You'll summarise every day:

| What | For whom | Shape |
|---|---|---|
| a vendor advisory | the SOC | one line: *Affected... Fix... Urgent...* (Week 9) |
| a threat report | managers | 3 to 5 sentences: what it says + does it matter to us |
| an incident | the board | executive summary: what happened, impact, what we've done, what we need |
| a long email thread | a colleague joining late | TL;DR + the decision needed |
| a research paper | your lecturer | one paragraph, with a reference (tomorrow) |
| a meeting | everyone who was there | decisions and actions, with owners and dates |

**The "so what for us" sentence** is what turns a summary into **useful** work. A director doesn't only want to know what Corvel says. She wants to know whether Northstar should worry. Add it, clearly marked as yours.

---

## Summary (read twice)

- **A summary:** shorter; **main ideas** only; **your own words**; **accurate**; for a **reader and purpose**. Not a collage.
- **Find the main ideas:** title, executive summary, headings, topic sentences, conclusion, signal phrases. Keep main ideas; maybe one key number; drop examples, background and repetition.
- **Five steps:** read → note (keywords) → **close** → write → check.
- **Lengths:** one sentence (source + verb + main point + so what); **TL;DR**; executive summary.
- **Reporting verbs:** *says, finds, shows, argues, claims, suggests, warns, recommends, concludes*. Present simple. Choose by meaning and strength.
- **Keep the certainty** (*may, estimates, in its sample*). **Attribute** (*according to*); put your *so what* in a separate sentence.

---

## Checklist: tick when done

- [ ] Wrote down the reader and the question before summarising.
- [ ] Sorted ten sentences from a real article into main idea, detail, example, background and repetition.
- [ ] Did the five steps on one real article, and **closed** it before writing.
- [ ] Wrote a one-sentence summary, a TL;DR and a three-sentence summary of the same text.
- [ ] Used five different reporting verbs correctly.
- [ ] Checked my summary for changed certainty.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Say it before you write it.** Like Marta did with Bilal: close the text, and tell someone (or your phone's recorder) what it says, in 30 seconds. If you can say it clearly, write down what you said, then tidy it. If you can't, you don't understand it yet: go back to the text. Speaking first is the fastest way to stop yourself from copying.

## Study tip

**Summarise one article a day in one sentence.** For a week, at the end of each day, choose one thing you read (a security news article, a lecture slide, a chapter section) and write **one sentence** in your notebook: *[Source] + reporting verb + main point.* No more. After a week, you'll have seven summaries, and a habit that will help you in every exam, essay and report you ever write.

---

## Revision questions

1. Give **four** differences between a summary and the original text.
2. Main idea, detail, example or background? (a) *Phishing remains the most common way attackers get into organisations.* (b) *In one case, a hospital lost access to patient records for three weeks.* (c) *Phishing first appeared in the 1990s.* (d) *67% of the incidents in the sample began with a phishing email.*
3. Put the five steps of summarising in order: *write, close, check, note, read*. Which one is the most important, and why?
4. Write a one-sentence summary of Bilal's story today (Chapter 71), using a reporting verb.
5. Choose the best reporting verb: (a) The NCSC ____ that organisations should patch internet-facing systems quickly. (b) The data ____ that smaller companies may be at higher risk. (c) The author ____ that passwords should be abolished, but many experts disagree.
6. What's wrong with these summaries? (a) Source: *AI may make phishing more convincing.* Summary: *AI makes phishing more convincing.* (b) Source: *In our survey of 200 UK retailers...* Summary: *Most companies...*
7. What does **TL;DR** mean? Write one for Bilal's second summary.

## Homework

1. **Five steps, one real text.** Choose a real security article or report (1,000+ words). Follow the five steps. Write a three-sentence summary for a manager, with a *so what for us* sentence (invent "us": a company, your university, your family).
2. **Three lengths.** Write a one-sentence summary and a TL;DR of the same text.
3. **Say it.** Record yourself summarising the article in 30 seconds, without looking at it.

---

## Connections: how today links to everything else

- **Week 9:** skimming and scanning: the first step of every summary.
- **Week 10:** linking words: summaries join ideas with *and, but, while, rather than*.
- **Week 12:** topic sentences and BLUF: where main ideas live, and where they go.
- **Week 13:** TL;DR at the top of a long email.
- **Tomorrow:** paraphrasing, quoting and citing: summaries for university need references.
- **Week 17:** the executive summary of a security report.
- **Week 20:** briefing the board: a spoken summary.

## End of English, Chapter 71

At 12:15, Priya came back from the board meeting and stopped at Bilal's desk again.

"The director who asked," she said. "She read your three sentences out loud to the board. Then she asked me two questions: how long until StaffHub has MFA, and whether we check our suppliers properly." Priya paused. "Those were exactly the right questions. Because your summary didn't just tell them what Corvel says. It told them where **we** are."

"Marta made me close the report."

"Marta's clever." Priya almost smiled. "I'll tell you something. That report has a 2-page executive summary, written by Corvel's marketing team. I read it last week. I couldn't have told you what it said." She tapped his desk. "Forty-eight pages, and the most useful thing about it was three sentences written by someone who closed it."

She went back to her office. Marta, who'd been listening, said without looking up: "*A collage.* You'll never forget that word now."

He wouldn't. He wrote it in his vocabulary notebook, under *C*, with a note: ***[C] = countable. Also: what I do when I'm scared of not understanding.***

---

## A word for you before you sleep

Today you learned that summarising isn't making a text shorter. It's **understanding** a text so well that you can tell its main ideas to someone else, in your own words, for their purpose. That's why it's one of the most valuable skills at work and at university: it proves you understood. And the most important step is the simplest one: **close** the text before you write. Tomorrow: how to use other people's words and ideas honestly.

---

## Notes (hard words explained)

- **Collage:** a picture made by sticking pieces of paper, photos or other materials onto a surface. (Here: a "summary" made of sentences copied from the original.)
- **Threat landscape:** the overall picture of the threats an organisation or a country faces at a particular time.
- **Executive summary:** a short summary at the start of a long report, written for busy senior readers.
- **Exfiltration:** stealing data by copying it out of an organisation's network. *Data exfiltration-only extortion* = stealing data and demanding money not to publish it, without encrypting anything.
- **Mid-market / mid-sized company:** a company that's neither small nor very large (definitions vary; often between about 50 and 1,000 employees).
