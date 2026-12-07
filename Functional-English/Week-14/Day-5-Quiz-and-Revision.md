# English Week 14, Day 5: Quiz and Revision

**Type:** Revision + quiz
**Time:** about 1 hour
**You need:** your English notebook, Dan's four questions, a pen, a pen of a different colour, a timer. **No dictionary and no translator during the quiz.**

---

## Yesterday, today, tomorrow

- **Yesterday:** 20 exercises. Bilal got **20/20**, for the first time. Marta replied: *Now write one for a bug that you haven't found yet.* Hira's *broken!!!* became a real bug report after four questions, and Ayesha fixed her menu on phones.
- **Today:** revise the week, a 30-minute quiz, then mark it.
- **Next week:** **summaries and sources**: finding the main idea, the one-sentence summary and the TL;DR, paraphrasing in your own words, quoting, **Harvard referencing** (as used at LJMU), plagiarism, and the honest use of AI. And a workshop where you summarise a security advisory for a manager.

## Our story: Kev's second report (English, Chapter 70)

On Tuesday, after the bank holiday weekend, Kev rolled his chair over to Bilal's desk at lunchtime, which he had never done before.

"Can I ask you something?" he said. "Without you putting it in your little course?"

"I can't promise that."

Kev sighed. "Fine." He turned his laptop around. On the screen was a bug bounty platform, and a programme page: **Helmsby Software**, the company whose remote gateway Northstar used. *Scope: helmsby.example (all subdomains). Rewards: £100 to £5,000.*

"I've been doing a bit of bounty hunting again," said Kev. "In scope, following their rules. Properly, this time. Weekends." He lowered his voice. "I found something. On their customer support portal. You can see other customers' ticket **titles**, not the content, by changing a number in the URL."

"An IDOR," said Bilal.

"An IDOR. Medium, probably. Ticket titles can be sensitive: *VPN breach at our London office*, that kind of thing." He looked at his screen. "I've written the report. It's the first one I've written since the one that got me banned. I don't want to mess it up again."

He showed it to Bilal.

> ***Title:** IDOR on support portal!!! can see other customers tickets*
> *hi, i found an idor on your support portal, if you change the ticket id you see other peoples tickets. its a serious issue pls fix. screenshot attached. thanks kev*

Bilal read it twice. Then he looked at Kev, who was watching him with the expression of a man waiting for a dentist.

"It's honest," said Bilal carefully. "And it's polite. That's already better than last time." He turned the laptop back towards Kev. "But they can't reproduce it. Which URL? Which account? What did you see, exactly: the whole ticket, or the title? *Other people's tickets* sounds like everything. You told me it's only the titles. And there's no **what I did and didn't do**. They don't know you. They'll wonder how many tickets you looked at."

"Two," said Kev. "My own test ticket, and one other, to check. I stopped there."

"Then **say** that. It's the most important sentence in the report."

They rewrote it together over Kev's sandwich and Bilal's yoghurt (Marta had started leaving one on his desk on Tuesdays, without comment). Title in the pattern. Environment: the test account the programme gave him. Four numbered steps, with `<ticket-id>` as the placeholder. Expected and actual, as a pair: *the portal returns "Access denied"* / *the portal shows the title, date and status of another customer's ticket*. Impact in careful words. A clear section: *I viewed my own test ticket and one ticket belonging to another customer, to confirm the issue. I did not view any further tickets, did not attempt to access ticket contents, and have not kept any data.*

Kev submitted it at 13:55.

On Thursday, he came to work with a box of sausage rolls from the bakery round the corner and put it on the SOC table without a word. Then he turned his laptop towards Bilal.

> ***Status:** Triaged. Severity: Medium. Reward: £350.*
> ***Comment from Helmsby security team:** Thank you for a very clear report. We reproduced it in five minutes. We especially appreciated the description of the testing you did and didn't do.*

"First reward," said Kev. "Fifteen years in security." He took a sausage roll. "Don't you dare put this in your course."

> **Big question for you:** Kev's first report, at twenty, got him banned. His second, fifteen years later, got a reward and a thank-you. He didn't learn more about security in between: he already knew it. What did he learn? Why do you think it took him so long, and why did he finally ask someone for help?

---

## Part 1: Revision (20 minutes)

### Week 14 in one page

| Day | Big idea | Remember |
|---|---|---|
| **1** | The bug report | **Dan's four questions:** Can I make it happen? What should happen? What happens instead? How bad is it? **Title:** *component: what goes wrong, when / for whom*. **Environment:** version, production/test, OS + browser, account type, date + time, data. **Steps:** numbered, one action each, imperative, exact, from the beginning, **tested**. **Expected vs actual:** a pair, present simple / *should*, exact errors in quotes. Never *doesn't work, weird, broken*. **Frequency** (*5 out of 5*). **Severity** (how bad) vs **priority** (how soon). **Security impact:** condition + effect + data (C, I, A). **Evidence**, redacted. **Tone:** about the code, not the coder; no capitals or exclamation marks; a fix only as a suggestion. |
| **2** | Responsible disclosure | Report **privately** first; time to fix; publish only after, if at all. **VDP**, **bug bounty**, **scope**, **safe harbour**. **The law** (UK: Computer Misuse Act 1990): accidental discovery → **stop, report**. **Don't:** access more, download, keep, test further, ask for money, threaten, post, exaggerate, send details to `info@`. **Contact:** `/.well-known/security.txt` → VDP → search → short first-contact message. **Report:** summary, asset, how I found it, minimal steps, careful impact, **what I did and didn't do**, redacted evidence, suggested fix, next steps. *I'm not asking for anything in return.* |
| **3** | Workshop | Notes at the moment, with exact times. Ask permission before testing. Include the **limits** honestly. Hand it over out loud in 45 seconds. |
| **4** | Practice | Teach people how to report to you. Learn the vulnerability words: SQL injection, XSS, IDOR, broken access control. |

### Quick self-test (out loud)

1. Say Dan's four questions.
2. Give the title pattern, with an example.
3. Name six things in the environment section.
4. What's the difference between severity and priority? Give an example where they're different.
5. Replace *It doesn't work* with three better actual results.
6. Name five things you must **not** do when you find a vulnerability by accident.
7. Where's `security.txt`? What does it tell you?
8. Say a "what I did and didn't do" section for Kev's Helmsby bug, in 20 seconds.

### Your vocabulary notebook

You should have **about 255** words now. This week's key words: *reproduce, steps to reproduce, expected result, actual result, environment, production, severity, priority, evidence, redact, add-in, responsible disclosure, VDP, bug bounty, scope, safe harbour, directory listing, extortion, ultimatum, access control, route, XSS, IDOR, brute force*. Mark each **[C]** or **[U]**.

---

## Part 2: The quiz (30 minutes)

**Rules:** no dictionary, no translator, no lessons. Timer: **30 minutes**. Total: **24 marks**.

### Part A: Multiple choice (8 marks, 1 each)

**1.** Which is the **best** bug report title?
(a) *Login bug* (b) *LOGIN BROKEN!!!* (c) *Login page: "Invalid session" error after password reset, Safari only* (d) *Please fix login*

**2.** Which is the best **actual result**?
(a) *It doesn't work.* (b) *Something weird happens.* (c) *The page shows "Error 403: Forbidden" and no file downloads.* (d) *It's broken again.*

**3.** Which step is written **correctly**?
(a) *Then you should maybe click on save.* (b) *Click **Save**.* (c) *Saving.* (d) *I clicked save and it crashed.*

**4.** **Priority** means:
(a) how serious the bug is technically (b) how soon it should be fixed (c) how often it happens (d) who found it

**5.** You find, by accident, an open folder of customer files on a company's website. What should you do **first**?
(a) Download a few files as proof. (b) Stop, don't open anything, and look for a security contact. (c) Post a warning on social media. (d) Ask how much they pay for bugs.

**6.** Where do you look for a company's security contact?
(a) `/admin/contact.html` (b) `/.well-known/security.txt` (c) `/robots.txt` (d) the CEO's personal email

**7.** Which sentence is about the **code**, not the coder?
(a) *You forgot to check the input.* (b) *Who wrote this?* (c) *The search field doesn't check the input.* (d) *Obviously this wasn't tested.*

**8.** Which impact statement is **careful and honest**, if you haven't opened any files?
(a) *All your customers' data has been stolen.* (b) *The file names suggest the files may contain customer addresses.* (c) *This is the worst bug ever.* (d) *Hackers are already using this.*

### Part B: Short answers (10 marks, 2 each)

**9.** Rewrite these titles using the pattern. Invent details. (1 each)
(a) *Error* (b) *HR app security problem!!!*

**10.** Rewrite as **numbered steps**. (2)
> *I logged in as a normal user and went to Reports and picked last month and pressed Export and it gave me an error.*

**11.** Write an **expected / actual** pair. (2)
> *A user clicks "Log out", then presses the browser's Back button, and sees their account page with their bank details.*

**12.** Rewrite in a neutral, cooperative tone. (1 each)
(a) *Your website is totally insecure. Fix it NOW.*
(b) *I'll publish this unless you pay me.*

**13.** Write a **"what I did and didn't do"** section (three sentences) from these facts: *you saw the exposed page once, on 27 May at 21:10; you didn't click any links on it; you took one screenshot and blurred the names.* (2)

### Part C: Write a bug report (6 marks)

**14.** Write a full **internal bug report** (**150 to 200 words**, not counting the title) from these notes.

> *Expenses app 1.7.2, production. Firefox 126, Windows 11, test account test.bilal03. 28 May, 14:20 UK time. Upload a receipt → the "Download receipt" link is https://expenses.northstar.example/receipts/<number>.pdf. Numbers go up by 1 for each new receipt. Changed my number (5521) to 5520 → another employee's receipt PDF opened (name, amount, card's last 4 digits). Tested with Marta's OK, own receipt + one other, then stopped. 3 out of 3 with nearby numbers. Any logged-in staff member can do it. About 400 staff use the app. Suggested fix: check that the receipt belongs to the logged-in user, or that the user is their manager.*

**Include:** title; environment; steps; expected and actual; frequency; security impact (condition + effect); what you tested and didn't; evidence; suggested fix. Neutral tone.

Marking for 14: **1** title in the pattern; **1** environment complete; **1** steps numbered, imperative, exact, reproducible; **1** expected/actual pair, exact; **1** security impact with condition and effect, severity justified, and what you did and didn't test; **1** neutral tone, about the code, correct grammar, no personal data.

---

## Part 3: Mark it (10 minutes)

1. Open [Answers.md](Answers.md), section **Day 5: Quiz answers**.
2. Mark in a different colour. Use the marking points honestly for Part C.
3. Your mark out of 24 × 20 ÷ 24 = your mark out of 20. Write it in [PROGRESS.md](../PROGRESS.md).

| Mark /20 | What to do |
|---|---|
| 17 to 20 | Go on to Week 15. |
| 13 to 16 | Go on, and write one bug report for a real (small) problem in an app you use. |
| 10 to 12 | Repeat Day 1, Parts 2 to 6, and Day 2, Parts 2 to 6, and the Day 4 exercises you got wrong. |
| under 10 | Repeat the week. Bug reports and disclosure are daily work in security. |

## Part 4: Close the week

1. **Top mistakes:** update "My top 10 mistakes". Is *doesn't work* on it? A step with two actions? Put ***Can I make it happen? Should? Instead? How bad?*** on your grammar card.
2. **Words:** count and write the number.
3. **Recording:** Week 14: your 45-second handover to Dan (Day 3, Task 5).
4. **One sentence:** the most important thing you've learned this week.
5. **Next week is the last before the midterm.** Look at your "My top 10 mistakes" page. Choose the **three** that still happen most. Write them on a new sticky note.

## Checklist: tick when done

- [ ] Did the revision and self-test out loud.
- [ ] Reviewed my vocabulary notebook.
- [ ] Did the quiz in 30 minutes, with no help.
- [ ] Marked it and wrote my mark in PROGRESS.md.
- [ ] Updated my top mistakes, word count and recordings.
- [ ] Wrote my three biggest mistakes on a sticky note.

## Skill tip

**Ask for help with the writing, even when you know the technology.** Kev had fifteen years of security experience and still asked a junior colleague to read his report. That's not weakness: it's how professionals work. Writers have editors. Developers have code reviews. Before you send anything important (a disclosure, a report to a manager, an email to a stranger), ask one person to read it, as the reader would. Then listen.

## Study tip

**Read public bug bounty reports.** Some bug bounty platforms publish **disclosed reports**: real reports, with the companies' permission, after the bugs were fixed. Read three. Notice the titles, the steps, the careful impact, the "what I tested" sections, and the replies from the companies. Copy the best phrases into your phrase bank. You'll see the difference between reports that were rewarded quickly and reports that went back and forth for weeks.

---

## Connections: how today links to everything else

- **Week 4:** timelines and exact times.
- **Week 9:** reading advisories: the published end of a disclosure.
- **Week 11:** cause, condition, effect, and honest language.
- **Week 13:** emails to strangers; neutral tone.
- **Week 15:** summaries and sources: reading long reports and writing short ones.
- **Week 17:** security reports: findings with risk ratings.
- **Your degree:** professional ethics, the Computer Misuse Act, and web security vulnerabilities.

## End of English, Chapter 70

Bilal didn't put Kev's sausage rolls in his course. Not that week, anyway.

But on Friday, Kev did something stranger. He sent a message to the whole SOC channel, which he never did for anything that wasn't an alert.

> *New rule for this team (Marta agreed): every bug report or disclosure we send outside the company gets read by one other person first. Any of us. Doesn't matter who. Even me. ESPECIALLY me.*

Underneath, Nadia, on nights, replied first: *👍 I'll read yours, Kev.*

Then Jess: *Me too. I've read some of your tickets.*

Then Marta: *Approved. Good rule.*

Bilal read the thread, and then looked at the old sticky note in his notebook, the yellow one from his first day: ***SORRY, COULD YOU SAY THAT AGAIN?*** Asking for help had been the first thing Marta taught him. Five months later, Kev, the fastest, cleverest, most confident person in the SOC, had just made it a team rule.

He didn't reply in the channel. He just added a 👍.

Then, because next week was the last week before the midterm, he opened his notebook to a fresh page, and wrote the three mistakes that still happened most:

> *1. "the": still forgetting it, about 1 in 50.*
> *2. Long words when I'm nervous ("utilise", "commence").*
> *3. "Hi" when I should write "Dear".*

He stuck the note on his monitor, next to Graham's comment, which he'd photocopied and kept.

---

## A word for you before you sleep

This week, you learned to write for the people who fix things: developers inside your company, and strangers outside it who never asked for your help. You learned four questions, a set of parts, a list of things never to do, and a tone that makes people trust you. In the story, the most experienced person in the team learned the same lesson as the newest one: ask someone to read it first. Next week: the last new topic of Part 2. Summaries and sources.

---

## Notes (hard words explained)

- **Bank holiday:** a public holiday in the UK, when most businesses and banks are closed. The last Monday in May is one.
- **Bounty hunting:** (in security) looking for vulnerabilities in bug bounty programmes, to report them for rewards.
- **Triaged:** (here) checked and accepted by the company's security team, and given a severity.
- **Sausage roll:** a British snack: sausage meat wrapped in pastry and baked.
