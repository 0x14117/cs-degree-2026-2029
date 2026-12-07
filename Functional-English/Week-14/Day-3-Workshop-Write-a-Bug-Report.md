# English Week 14, Day 3: Workshop: Write a Bug Report

**Type:** Workshop (practical)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, Dan's four questions, a timer, your phone (to record yourself)

---

## Yesterday, today, tomorrow

- **Yesterday:** **responsible disclosure**: VDPs, bug bounties and scope; the law; the "don't" list; `security.txt`; a short first-contact message; the full disclosure report with **what I did and didn't do**; careful words for impact; a neutral tone with no threats. Mersey Print & Copy fixed its open folder in a day, and printed Ayesha's poster.
- **Today:** the workshop. You'll study a complete security bug report, fix a bad one, turn a page of messy notes into a plan, and then write a full bug report that a developer can act on **without asking you a single question**. Then you'll hand it over out loud.
- **Tomorrow:** 20 practice exercises.

## Our story: The link that didn't need a password (English, Chapter 68)

On Thursday morning, Graham asked Bilal for help. He needed to send a large spreadsheet to the auditors, and the intranet's file-sharing tool, **NorthShare**, kept confusing him.

"It asks me if the link should be *Internal only* or *Anyone with the link*," Graham said. "Internal only, obviously. It's the budget."

Bilal showed him how. *Internal only.* Copy the link. Graham pasted it into his email.

Then, out of habit (the habit of someone who has spent five months reading logs), Bilal opened a **private** browser window on his own laptop, where he wasn't logged in to anything, and pasted the link. As expected, NorthShare showed a login page.

But the link was long, and Bilal noticed that it ended in `/view`. He remembered something Dan had said once, about how NorthShare built its URLs. He didn't change anything himself. He just looked at the browser's address bar, and at the **Download** button on Graham's screen, and asked Graham to hover over it.

The download link was the same address, ending in `/download` instead of `/view`.

He stopped there. He didn't try it. NorthShare was Northstar's own system, and testing it wasn't his job without permission. He wrote a message to Marta:

> *@Marta Possible access-control bug in NorthShare: "Internal only" links might be downloadable without login if /view is changed to /download. I haven't tested it. May I test it on a test file I create myself?*

Marta replied in a minute: *Yes. Your own test file only. Tell Dan's team either way.*

He created a test file, `bilal-test-do-not-open.txt`, containing one line: *This is a test.* He shared it as *Internal only*. He opened the `/view` link in a private window: login page. He changed `/view` to `/download`.

The file downloaded. No login. No password. Nothing.

He sat very still for a moment. Then he picked up his notebook and started writing down everything, exactly, before he forgot any of it: the time, the browser, the version number at the bottom of the NorthShare page, the exact URLs (with the long random part replaced by `<id>`), what he'd seen at each step.

Then he wrote the bug report.

> **Big question for you:** Bilal noticed the bug, but he **asked permission** before testing it, even on his own company's system, and even though it would have taken him five seconds. Was that too careful? What could go wrong if every analyst tested every idea immediately? Where's the line between curiosity and responsibility?

---

## How to work today

1. **Dan's four questions** must be answered in every report: *Can I make it happen? What should happen? What happens instead? How bad is it?*
2. **Test your steps** in your head, as a stranger.
3. **About the code, not the coder.**
4. **Redact** anything secret or personal.

---

## Task 1: Study a model security bug report (15 minutes)

This is Jess's report on the StaffHub reset-token bug from Week 11, written in the full format. Read it twice.

> ***Title:** StaffHub: password reset links never expire and can be reused after a password change*
>
> ***Environment:** StaffHub 2.8.0, production. Tested in Firefox 125 on Windows 11 with a test account (`test.jess01`). 8 April 2026, 14:00 to 14:30 UK time.*
>
> ***Summary:** a password reset link keeps working for ever, even after it has been used and after the password has been changed. Anyone who finds an old reset email can take over the account.*
>
> ***Steps to reproduce:***
> *1. On the StaffHub login page, click **Forgot password**, and enter `test.jess01`.*
> *2. Open the reset email and click the link. Set a new password.*
> *3. Log in with the new password, then log out.*
> *4. Open the same reset link from step 2 again.*
>
> ***Expected result:** the link is rejected with a message such as "This link has expired".*
>
> ***Actual result:** the reset page opens, and a new password can be set. This also works 7 days after the original email (tested with an older email for the same account).*
>
> ***Frequency:** every time (5 out of 5).*
>
> ***Security impact (High):***
> *- **Condition:** the attacker needs a user's old reset email, for example from a compromised or forwarded mailbox.*
> *- **Effect:** they can reset the password and take over the StaffHub account, including bank details for salary payments.*
> *- StaffHub has no MFA, so nothing else stops them.*
>
> ***Evidence:** screenshots of steps 2 and 4; server log lines for both resets (attached; the token values are redacted).*
>
> ***Suggested fix:** make reset tokens expire after 30 minutes and work only once; invalidate all existing tokens.*

Answer in your notebook:

(a) Find the answers to **Dan's four questions**. Where is each one?
(b) Why did Jess use a **test account**, not a real person's account?
(c) The title has three parts. What are they?
(d) The **actual result** has two sentences. Why is the second one important?
(e) Find the **condition** and the **effect**. Why are they in the security impact section?
(f) What has Jess **redacted**, and why?
(g) Find **one** passive and say why it fits. Find **one** place where the report is about the code, not the coder.

---

## Task 2: Fix a bad bug report (15 minutes)

> ***Title:** HR app problem!!!*
>
> *Hi team,*
>
> *The HR app is broken again. When I upload a document it does something weird and I think anyone can see other people's documents which is a massive security hole. Someone obviously didn't test this properly. Please fix ASAP, this is really bad.*
>
> *Also the logo is blurry on the login page.*
>
> *Thanks*

1. Find **at least eight** problems. (Use Dan's four questions, the parts of a bug report, and the tone rules.)
2. Rewrite the **title** in the pattern *component: what goes wrong, when / for whom*. Invent the details.
3. What **questions** would the developer have to ask before they could start? Write **five**.
4. What should happen to the line about the **logo**?

---

## Task 3: Plan the NorthShare report (15 minutes)

These are Bilal's notes from his notebook, written in a hurry.

> *Thu 21 May. Graham, budget file, NorthShare, Internal only.*
> *NorthShare version at bottom of page: 4.2.3 (production).*
> *Chrome 125, Win 11. Private window = not logged in.*
> *Asked Marta 10:12, OK 10:13, own test file only.*
> *Created `bilal-test-do-not-open.txt` ("This is a test.") 10:15, shared Internal only.*
> */view link in private window → login page (correct).*
> */download link (same id) in private window → FILE DOWNLOADED, no login!!! 10:17*
> *Tried 3x, every time. Also with a 2nd test file (PDF) → same.*
> *"Anyone with the link" links → download without login (correct, by design).*
> *Didn't try other people's files. Didn't guess ids.*
> *Ids look random (long), 32 chars → hard to guess. But: links get forwarded, pasted in tickets, emails to auditors...*
> *Who's affected: every Internal only file shared by link. Budget, HR, contracts?*
> *Graham's budget email: not sent outside yet (he was still writing it).*

**Plan:**

1. **Title:** component + what goes wrong + when.
2. **Environment:** list every detail you'll include.
3. **Steps:** write them as numbered imperatives. Use `<id>` as the placeholder for the random part of the link.
4. **Expected** and **actual**: write them as a pair.
5. **Frequency**: what exactly did Bilal test?
6. **Condition** and **effect**: what does an attacker need? (Note: the ids are hard to guess. So **how** would an attacker get a link?) What could they get?
7. **What makes it *less* serious?** (Be honest: a good report includes the limits.) **What makes it *more* serious?**
8. **What Bilal did and didn't do**: this is internal, but it still matters. Why?
9. **Severity**: your choice, with one sentence of reason.

---

## Task 4: Write it (25 minutes)

Write the full bug report for Dan's team, in a **restricted** ticket.

- **200 to 280 words** (not counting the title).
- All the parts: **title, environment, summary, steps, expected, actual, frequency, security impact** (condition + effect + limits), **what I tested**, **evidence**, **suggested fix**.
- Steps: numbered, imperative, exact, one action each, with `<id>`.
- Expected and actual: a pair, present simple, exact.
- **Careful words** for what you haven't tested (other users' files, other file types).
- About the **code**, not the coder.
- No real file names or ids from other people; no personal data.

**Check it:**
- [ ] Could Dan reproduce it without asking you anything?
- [ ] Are Dan's four questions all answered?
- [ ] Is the severity justified by the condition and effect, not by emotion?
- [ ] Does it say what you **didn't** test?
- [ ] No *doesn't work*, no *weird*, no capitals, no exclamation marks.
- [ ] Count the words.

---

## Task 5: Hand it over out loud (10 minutes)

After sending the ticket, Bilal walks over to Dan's desk to tell him. Dan has 45 seconds before a meeting.

1. **Prepare** a 45-second spoken handover: Dan's four questions, in spoken English. Start with the most important thing.
2. **Record** it. Under 45 seconds?
3. **Practise two answers** (one or two sentences each):
   - Dan: *"The ids are 32 random characters. Nobody's going to guess them. Is this really High?"*
   - Dan: *"Did you try it on anyone else's files?"*
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 14, NorthShare bug handover to Dan, 45 seconds, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Analysis** (Tasks 1 and 2) | many wrong | most answered; some problems found | Task 1 well answered; 8+ problems and 5 good questions in Task 2 |
| **Steps and results** (Task 4) | vague steps / no expected-actual pair | steps clear but one missing or not exact | numbered, imperative, exact, reproducible; a clear expected/actual pair |
| **Security impact** (Task 4) | missing or emotional | condition or effect missing, or no limits | condition, effect, honest limits; severity justified |
| **Language and tone** (Task 4) | *doesn't work*, blame, capitals | one or two slips | neutral, precise, careful words for untested things; about the code |
| **Speaking** (Task 5) | did not record | recorded once, or over 45 seconds | recorded twice, under 45 seconds, both answers practised |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Analysed Jess's model report (Task 1).
- [ ] Diagnosed and partly rewrote the bad report (Task 2).
- [ ] Planned the NorthShare report from Bilal's notes (Task 3).
- [ ] Wrote the full report and checked it (Task 4).
- [ ] Recorded the handover to Dan twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**Write your notes as if you'll forget everything.** Bilal wrote down the time, version, browser and every step **while** he was testing, not afterwards. Memory is terrible at details: by the afternoon, you'll remember *something like Chrome* and *about ten o'clock*. Good bug reports start with good notes, and good notes are written at the moment, with exact times. It's the same habit as an incident timeline (Week 4).

## Study tip

**Turn one of your own problems into a bug report.** Next time something on your computer, phone or university system goes wrong, don't just complain or restart. Write a proper bug report, even if you never send it: title, environment, steps, expected, actual. After three or four, you'll start to **think** in bug-report shapes, and you'll notice that writing the steps often shows you the cause yourself.

---

## Connections: how today links to everything else

- **Week 4:** timelines and exact times: your notes.
- **Week 10:** URLs, file names and placeholders (`<id>`) inside sentences.
- **Week 11:** cause, condition, effect, fix; the passive for focus on the code.
- **Week 13:** asking permission and escalating in one clear message.
- **Days 1 and 2:** the bug report and responsible disclosure.
- **Week 17:** security reports: each finding is a bug report with a risk rating and a recommendation.
- **Week 23:** phrasal verbs at work: *set up, log in, roll out, raise a ticket*.

## End of English, Chapter 68

Bilal's report was 247 words. He read it once more, checked that no real ids were in it, and sent it as a restricted ticket at 10:41.

Then he walked to Dan's desk. Dan was putting his jacket on for a meeting.

"Forty-five seconds," said Bilal. "NorthShare. *Internal only* links can be downloaded without logging in, if you change `/view` to `/download`. I tested it on my own test files, with Marta's OK, three times. It's in a restricted ticket."

Dan stopped, with one arm in his jacket.

"The ids are random," he said. "Thirty-two characters. Nobody's going to guess them."

"Nobody needs to guess them," said Bilal. "Graham was about to send one to the auditors. People paste them into emails and tickets every day. The link **is** the password, but nobody knows that, because the button says *Internal only*."

Dan took his arm out of his jacket again. He sat down.

"I'll be ten minutes late," he said, to nobody in particular. He opened the ticket. He read it, top to bottom, without speaking. Then he opened a code file, scrolled, and stopped.

"There," he said quietly, pointing at the screen. "The download handler. It checks the share type, but only on the view route." He looked up. "This is a one-line fix. One line. It's been like this for three years."

He was eleven minutes late to his meeting. The fix went live at 15:00, with a note in the release log: *Fixed: access check missing on NorthShare download route. Reported by B. Khan (SOC).*

Graham sent his budget spreadsheet to the auditors at 15:20, through the fixed link, without ever knowing why he'd had to wait.

---

## A word for you before you sleep

Today you wrote the kind of document that quietly makes systems safer: a bug report so clear that a developer understood it, believed it, and fixed it the same day. It started with curiosity, became responsibility when Bilal asked permission, and became a fix because the words were exact. That's the pattern of a good security career: notice, stop, ask, test carefully, write clearly. Tomorrow: practice.

---

## Notes (hard words explained)

- **Access control:** the rules that decide who is allowed to see or do what in a system. An *access-control bug* lets someone see or do something they shouldn't.
- **Private window:** (in a browser) a window that doesn't use your saved logins or cookies, so you see a website as a stranger would.
- **Route:** (in web development) the part of a URL that decides which piece of code runs, like `/view` or `/download`.
- **Release log:** a list of the changes in each new version of a system (also called a *changelog*: Week 9).
