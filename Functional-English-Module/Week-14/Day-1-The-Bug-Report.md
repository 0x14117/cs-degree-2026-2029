# English Week 14, Day 1: The Bug Report: Steps, Expected, Actual

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours, any app or website on your computer (you'll practise writing steps for it)

---

## Yesterday, today, tomorrow

- **Last week:** **emails and chat**: subject lines, the request first, polite requests, replies and follow-ups, two Englishes (*revert*, *do the needful*), no naked *Hi*, escalating, saying no, apologising, incident updates (confirmed vs suspected). A lecturer asked Bilal who taught him to write.
- **Today:** **the bug report**: how to describe a problem so precisely that someone else can **see it happen**, understand **how bad** it is, and **fix** it, without asking you a single question. Title, environment, steps to reproduce, expected and actual results, impact, evidence.
- **Tomorrow:** **responsible disclosure**: reporting a security bug to a company you **don't** work for, in a neutral, professional tone.

## Our story: Works on my machine (English, Chapter 66)

On Thursday, Dan came to the SOC at 14:00, as promised, with his laptop and a cup of tea that he held like a weapon.

"Marta says you want to learn bug reports," he said. "Good. I've prepared some examples." He turned his laptop around. "These are real. From this building. All from security people."

> ***Title:** Login broken*
> *The login doesn't work. Pls fix urgent.*

> ***Title:** BIG SECURITY ISSUE!!!!*
> *The website has a vulnerability, I tested it and it is very dangerous. Need fix ASAP before hackers find it.*

> ***Title:** StaffHub*
> *Sometimes when I go to my profile something weird happens with the page and also the payslip download is slow and I think the font is wrong on the holiday page.*

Bilal read them. One of them, he was fairly sure, was Kev's.

"What's wrong with them?" asked Dan. He didn't wait for an answer. "I'll tell you what I do when I get one of these. First, I try to make the bug happen on my machine. I open the login page. I log in. It works." He spread his hands. "So now I have to write back: *Works on my machine. Which browser? Which account? What did you type? What did you see?* And I wait a day for an answer. And the answer is: *It's fine now.*" He drank his tea. "Half my week is spent asking questions that should have been answered in the first message."

"So what should a bug report say?" asked Bilal.

Dan held up four fingers.

"Four questions. Every developer in the world asks them. One: **can I make it happen?** Give me the steps, exactly, so that I can do what you did. Two: **what should happen?** Three: **what happens instead?** Not *it's broken*. What do you **see**? The exact error, the exact number, a screenshot. Four: **how bad is it?** Who's affected, how often, and what can an attacker do?"

He folded his fingers back down.

"Answer those four, and I can fix most bugs in an hour. Don't, and it takes a week, and we both hate each other by the end."

"That's it? Four questions?"

"Four questions," said Dan. "And one rule: write about the **code**, not about the **coder**." He nodded at the second example. "*BIG SECURITY ISSUE*, with four exclamation marks. You know who wrote the code that ticket was about?"

Bilal shook his head.

"Me. I was twenty-six. I read that ticket and I wanted to hide under my desk for a week. I didn't fix it any faster because of the exclamation marks. I fixed it slower, because I was scared."

> **Big question for you:** Dan says he fixed the bug *slower* because the report scared him. Why might fear make people work worse, not better? When someone tells **you** about a mistake you've made, what kind of message helps you fix it, and what kind makes you defensive?

---

## Today's goals

By the end of today, you will be able to:

1. Explain why bug reports fail, and what developers need.
2. Write a clear, specific **title**.
3. Describe the **environment** precisely.
4. Write **steps to reproduce**[N1] that anyone can follow.
5. Separate the **expected** result from the **actual** result, with exact evidence.
6. Describe **impact**, **severity** and **frequency**, including **security impact**.
7. Use a **neutral** tone: about the code, not the coder.

---

## Part 1: Why bug reports fail

| Problem | Example | What the developer thinks |
|---|---|---|
| **Vague** | *It doesn't work.* / *Something weird happens.* | *What exactly?* |
| **Can't reproduce** | no steps, no version, no account type | *Works on my machine.* |
| **Too many bugs in one** | *the profile, the payslip, the font...* | *Which one is the bug? Three tickets, please.* |
| **A solution, not a problem** | *Please add a WAF.* | *Why? What's actually wrong?* |
| **Emotion instead of facts** | *BIG SECURITY ISSUE!!!!* | *Panic. Fear. Defence.* |
| **No impact** | *There's an error on the page.* | *Does it matter? Can it wait until next month?* |

All of these have the same cause: the writer knows what they saw, and **forgets that the reader didn't see it**. A bug report is a way of letting someone else **see what you saw**.

---

## Part 2: The parts of a bug report

| Part | Answers | Example |
|---|---|---|
| **Title** | *What and where, in one line?* | *StaffHub: payslip download fails with "Error 500" for files over 5 MB* |
| **Environment** | *Where did it happen?* | *StaffHub 3.4.1, production; Chrome 124 on Windows 11; standard staff account; 14 May, 10:20* |
| **Steps to reproduce** | *How can I make it happen?* | *1. Log in as a standard user. 2. Go to Payslips. 3. Click Download on any payslip from March 2026.* |
| **Expected result** | *What should happen?* | *The PDF payslip downloads.* |
| **Actual result** | *What happens instead?* | *The page shows "Error 500: Internal Server Error". No file downloads.* |
| **Frequency** | *How often?* | *Every time (5 out of 5 attempts), for March payslips only.* |
| **Impact / severity** | *How bad? Who's affected?* | *About 520 staff can't download March payslips. Medium.* |
| **Evidence** | *Show me.* | *Screenshot attached. Server log line at 10:20:14 attached.* |
| **Workaround** (if any) | *Can people work around it?* | *HR can email payslips on request.* |

### The title

A good title helps people **find** the bug and **understand** it from a list of a hundred others.

> **Pattern:** ***[component]: [what goes wrong] [when / for whom]***

| ❌ | ✅ |
|---|---|
| *Login broken* | *Login page: "Invalid session" error after password reset, on Safari only* |
| *StaffHub* | *StaffHub: profile page doesn't save phone number changes* |
| *BIG SECURITY ISSUE!!!!* | *TimeTrack: manager search allows SQL injection via the name field* |
| *Bug* | *Report Phishing button: no confirmation shown for emails with attachments over 10 MB* |

### The environment

Developers need to know **exactly** where the bug happened, because the same code can behave differently in different places.

- **Version** of the product (*3.4.1*), and **which** system (*production*, *test*, *staging*).
- **Operating system** and **browser** (with versions).
- **Account type** or **role** (*standard user*, *manager*, *admin*). Many bugs (and most security bugs) only affect some roles.
- **Date and time** (with time zone), so that developers can find it in the logs.
- **Data**: which record, which file, which input.

---

## Part 3: Steps to reproduce

This is the most important part. If the developer can make the bug happen, they can usually fix it.

### The rules

1. **Number** the steps.
2. **One action per step.**
3. Use the **imperative**: *Click, Go to, Type, Select, Log in, Wait.*
4. Be **exact**: the button's name in quotation marks, the exact text you typed (in code format), the exact menu path.
5. **Start from the beginning**: *Log in as...* Don't assume the reader is already where you were.
6. **Test your steps** before you send them: follow them yourself, exactly, from the start. Do they still work?

| ❌ | ✅ |
|---|---|
| *Go to the search and put a quote and it crashes.* | *1. Log in to TimeTrack as a manager.* |
| | *2. Go to **Team > Search**.* |
| | *3. In the **Name** field, type `O'Brien`.* |
| | *4. Click **Search**.* |

### Useful verbs for steps

*log in (as), go to, open, click, double-click, right-click, select, choose, type, enter, paste, upload, download, scroll to, hover over, drag, refresh, wait (for), submit, run, close, restart*

**Small words matter:** *click **on** the button* is common but *click the button* is shorter and fine. *Type **in** the field* / *type **into** the field*. *Select **from** the list*. *Go **to** the page*. *Log **in to** the site* (two words: *log in*, then *to*).

---

## Part 4: Expected and actual

These two lines are the heart of the report. Write them as a **pair**, in the **same** style, so that the difference jumps out.

| Expected | Actual |
|---|---|
| *The PDF payslip downloads.* | *The page shows "Error 500: Internal Server Error". No file downloads.* |
| *The search shows people named O'Brien.* | *The search shows a database error: `syntax error at or near "Brien"`.* |
| *A confirmation message appears: "Thank you for reporting".* | *No message appears. The email stays in the inbox.* |

**Grammar:**
- **Present simple** for both (it describes what the system **does**, every time): *The page **shows**... The file **downloads**...*
- Or ***should*** for expected: *The PDF **should** download.*
- **Past simple** only for what happened **once** when you tested: *At 10:20, the page **showed** Error 500.*

**Quote exact errors.** Copy the error message exactly, in quotation marks or code format (Week 10). Developers **search** for the exact text.

**Never write only:** *It doesn't work. It's broken. It crashes. Something weird happens. It's wrong.* These words describe your feeling, not what you saw. Replace each one with **what you saw**: a message, a number, a blank page, a missing file, a frozen screen for 30 seconds.

---

## Part 5: Impact, severity, priority and frequency

### Frequency

- *Every time (10 out of 10)*
- *About half the time (5 out of 10)*
- *Once, and I couldn't make it happen again* (still worth reporting, with all the details you have)
- *Only for files over 5 MB / only for managers / only on Safari*

### Severity vs priority

| | Means | Who decides | Example |
|---|---|---|---|
| **Severity** | how **bad** the bug is, technically | usually the reporter (you), with evidence | *High: any manager can read the whole database* |
| **Priority** | how **soon** it should be fixed | the team or product owner | *Fix this week* / *next release* |

A typo on the home page: **low** severity, but maybe **high** priority (the CEO saw it). An SQL injection on an internal test server that's switched off: **high** severity, maybe **lower** priority. (Remember Week 9: **severity is not risk**.)

Common severity words: ***critical** (or **blocker**), **high**, **medium**, **low***. Use your team's scale. Don't make everything critical.

### Security impact

For a **security** bug, add the **four-part shape** from Week 11: **cause, condition, effect, fix**. Developers need to know:
- **what an attacker can do** (*read any timesheet; change bank details; run code on the server*);
- **what the attacker needs** (*a manager account; network access; nothing*): the **condition**;
- **which data** is at risk (*personal data, payroll, passwords*).

You can describe this in terms of **confidentiality, integrity and availability**: *An attacker can **read** data they shouldn't (confidentiality), **change** it (integrity), or **stop** the system working (availability).*

### Evidence

- **Screenshots** (with the important part circled or highlighted; personal data hidden).
- **Exact error messages** and **log lines** (with timestamps).
- For web bugs: the **request** and **response** (from the browser's developer tools or a proxy).
- A short **screen recording**, if the steps are complicated.

⚠️ **Security evidence needs care.** Don't paste real passwords, tokens, session cookies or personal data into a ticket that many people can read. Replace them with *[REDACTED]* or a placeholder. For serious security bugs, use a **restricted** ticket that only the right people can see.

---

## Part 6: Tone: about the code, not the coder

A bug report goes to a real person, who may have written the code. Make it easy for them to fix it **without feeling attacked**.

| ❌ About the coder | ✅ About the code |
|---|---|
| *Your code doesn't check the input.* | *The search field doesn't check the input.* |
| *Who wrote this?? This is a basic mistake.* | *The query is built from user input without parameters.* |
| *You broke the login again.* | *Since release 3.4.1, the login page shows "Invalid session" after a password reset.* |
| *Obviously this should have been tested.* | *(say nothing: just give the steps)* |

**More tone rules:**
- **No capitals for emphasis**, no exclamation marks: *BIG SECURITY ISSUE!!!!* → *TimeTrack: SQL injection in the manager search (High)*.
- **Facts, not opinions:** *very dangerous* → *any manager can read every employee's timesheets*.
- **Problem, not solution:** describe what's wrong. You can **suggest** a fix (*Suggested fix: use parameterised queries*), but label it as a suggestion.
- **Thank** people when they fix it. Developers remember who wrote the good reports.

The **passive** can help (Week 11): *The input **is not checked*** puts the focus on the code, not on the person.

---

## Summary (read twice)

- **Dan's four questions:** Can I make it happen? What should happen? What happens instead? How bad is it?
- **Title:** *component: what goes wrong, when / for whom*.
- **Environment:** version, system (production/test), OS and browser, account type, date and time, data.
- **Steps:** numbered, one action each, imperative, exact (quotes and code format), from the beginning, **tested**.
- **Expected vs actual:** a pair, present simple (or *should*), **exact** errors. Never just *doesn't work*.
- **Frequency**, **severity** (how bad) vs **priority** (how soon). **Security impact:** what the attacker can do, what they need, which data (C, I, A).
- **Evidence:** screenshots, logs, requests; secrets **redacted**; restricted tickets for serious security bugs.
- **Tone:** about the code, not the coder. Facts, not capitals. Problem first; a fix only as a suggestion.

---

## Checklist: tick when done

- [ ] Learned Dan's four questions by heart.
- [ ] Rewrote the three bad titles from the story.
- [ ] Wrote steps to reproduce for something on my own computer (for example, changing the desktop background), and tested them on someone else.
- [ ] Wrote three expected/actual pairs.
- [ ] Explained the difference between severity and priority with my own example.
- [ ] Rewrote three "about the coder" sentences as "about the code".
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Test your steps on a stranger.** Before you send a bug report with steps, give the steps to someone who wasn't there: a colleague, a friend, even yourself after a cup of tea. Ask them to follow them **exactly**, without asking you anything. Wherever they stop or get confused, a step is missing. It feels slow. It saves a day of emails.

## Study tip

**Read real bug reports.** Many open-source projects keep their bug reports public, on GitHub or GitLab, in the **Issues** tab. Choose a popular project you use and read ten bug reports. Which ones got fixed fast? Which ones got questions back, like *Can you share the steps?* or *Which version?* Copy the best titles and expected/actual pairs into your phrase bank.

---

## Revision questions

1. What are Dan's four questions?
2. Rewrite these titles (invent details): (a) *Error* (b) *VPN problem* (c) *URGENT: website hacked???*
3. List **five** things that belong in the **environment** section.
4. Rewrite as numbered steps: *Go to the HR app and open your profile and change the phone number and save it and then it shows the old one again.*
5. Write the **expected** and **actual** results for question 4.
6. Severity or priority? (a) *how soon the bug should be fixed* (b) *how serious the bug is technically* (c) *Which one does the team or product owner usually decide?*
7. Rewrite about the code, not the coder: (a) *You forgot to check the file type.* (b) *Your update broke the search again.*

## Homework

1. **Find a real bug.** Find a small bug in any app or website you use (there are always some!). Write a full bug report: title, environment, steps, expected, actual, frequency, severity, evidence (a screenshot with personal data hidden).
2. **Test the steps.** Give your steps to a friend or family member. Did they make the bug happen? Fix the steps if not.
3. **Say it.** Explain your bug out loud in 30 seconds, using Dan's four questions as your structure. Record it.

---

## Connections: how today links to everything else

- **Week 9:** reading advisories and CVEs: the **published** version of a bug report.
- **Week 10:** commands, file names and error messages inside sentences: exact quotes and code format.
- **Week 11:** cause, condition, effect, fix: the security part of a bug report. The passive for focus on the code.
- **Week 12:** plain English and exact facts.
- **Week 13:** escalation: a security bug report sometimes needs an email and a chat message too.
- **Tomorrow:** responsible disclosure: reporting a bug to a company you don't know.
- **Week 17:** security reports: findings are bug reports with risk ratings and recommendations.

## End of English, Chapter 66

That afternoon, Bilal found a real bug.

It wasn't dramatic. Three users had told the service desk that the Report Phishing button "did nothing" when they clicked it. He'd assumed they were clicking the wrong thing. Then he tried it himself, on a test email, and it worked. Then he tried it on a test email with a large PDF attached. It didn't.

He wrote the bug report the way Dan had shown him. He tested his steps twice. He attached a screenshot and the add-in's log line. He checked the title against the pattern. He checked every sentence for *doesn't work*. He found one, and replaced it with what he'd actually seen.

> ***Title:** Report Phishing button: no confirmation and no report for emails with attachments over 10 MB*
>
> ***Environment:** Outlook desktop (Microsoft 365, version 2404) on Windows 11; Report Phishing add-in 1.2.0; standard staff account; tested 14 May, 15:10 to 15:25 UK time.*
>
> ***Steps to reproduce:***
> *1. Send a test email with a PDF attachment larger than 10 MB to your own mailbox.*
> *2. Open the email in Outlook desktop.*
> *3. Click **Report Phishing** (top right).*
>
> ***Expected result:** the message "Thank you for reporting" appears, the email moves out of the inbox, and a report arrives in the SOC queue.*
>
> ***Actual result:** no message appears. The email stays in the inbox. No report arrives in the SOC queue. The add-in log shows: `Payload too large (413)`.*
>
> ***Frequency:** every time (4 out of 4) with attachments over 10 MB. Emails under 10 MB work normally.*
>
> ***Impact:** Medium. Staff who report phishing emails with large attachments think they have reported them, but the SOC never receives them. Large attachments are common in invoice fraud.*
>
> ***Evidence:** screenshot and log line attached.*

He sent it to Dan's team at 15:40.

At 16:05, Dan walked over from the other side of the building, holding his laptop open like a tray.

"413," he said. "Payload too large. The add-in sends the whole email, attachment and all, and the server has a 10 MB limit." He put the laptop down. "I didn't have to ask you a single question." He looked almost offended. "Do you know how rare that is?"

"You told me how, two hours ago."

"I've told forty people how," said Dan. "You're the first one who listened." He picked up his laptop. "Fix will be in tomorrow's release. And Bilal?" He was already walking away. "*Large attachments are common in invoice fraud.* That's the line that moved it to the top of my list."

---

## A word for you before you sleep

Today you learned to write the most practical document in technology: the bug report. It's not literature. It's not even an explanation. It's a set of instructions that lets someone else see exactly what you saw, so that they can fix it. Dan's four questions will work for every bug you ever find, from a broken button to a critical vulnerability. And remember his rule: write about the code, not the coder. People fix things faster when they're not afraid. Tomorrow: reporting bugs to strangers.

---

## Notes (hard words explained)

- **[N1] Reproduce:** (here) to make a bug happen again, by doing the same things. *Steps to reproduce* (often written *STR*) are the exact actions that make it happen.
- **Production / test / staging:** *production* is the real system that real users use. *Test* and *staging* are copies used for testing before changes go live.
- **Add-in:** a small program that adds a feature to a bigger one, like the Report Phishing button in Outlook.
- **413 (Payload Too Large):** a web error code meaning the server refused the request because the data sent was too big.
- **Redact:** to hide or remove secret or private information from a document before others see it.
