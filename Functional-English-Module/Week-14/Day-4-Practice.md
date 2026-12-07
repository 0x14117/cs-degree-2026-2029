# English Week 14, Day 4: Practice

**Type:** 20 graded exercises, on your own
**Time:** 1 to 1.5 hours
**You need:** your English notebook, Dan's four questions, two pens of different colours, a timer

---

## Yesterday, today, tomorrow

- **Yesterday:** the workshop: Jess's model StaffHub report, a bad HR-app report diagnosed, Bilal's NorthShare notes turned into a plan, a full bug report, and a 45-second handover. Dan found the missing line in the download handler and fixed a three-year-old bug the same day.
- **Today:** 20 exercises on your own: the parts of a bug report, steps and results, responsible disclosure, and full reports.
- **Tomorrow:** the quiz, and revision.

## Our story: It's broken (English, Chapter 69)

On Sunday, before the lesson with Zainab and Hira started, Ayesha was upset.

"Hira says my website is broken," she said. "She sent me a message." She held her phone to the camera.

> *Ayesha ur website is broken!!! fix it!!!*

"What did she see?" asked Bilal.

"I don't know! She just said *broken*. I checked it on the laptop. It's fine. Everything works."

Bilal smiled. "Do you know what you just said? *Works on my machine.* That's what developers say. Every developer in the world." He told her about Dan: the tea, the four fingers, the four questions. "Next time someone says your website is broken, don't argue. Ask Dan's four questions."

When Hira joined the call, Ayesha was ready. She had written the questions in her notebook, in English, and she read them slowly, like a detective.

"Hira. One: what did you do? Two: what did you expect? Three: what happened instead? Four: is it bad?"

Hira giggled. Then she thought about it.

"One: I opened your website on my mother's phone. Two: I expected the menu at the top, like on the laptop. Three: the menu was on top of the words. You can't read the first line of the page. Four..." She thought. "It's a bit bad. You can still read the rest."

Ayesha stared at her. Then she grabbed her mother's phone from the kitchen, opened her website, and gasped.

The menu, which looked perfect on a laptop screen, sat on top of her title like a hat that was too big. Nobody on a phone could read the first line: *My name is Ayesha Khan, and I'm 12.*

"It **is** broken," she said. "Only on phones."

"Not broken," said Bilal. "It has a **bug**. On small screens, the menu covers the title. That's a bug report. You can fix that."

She fixed it that evening, with a search for *"menu covers text on mobile"*, a lot of muttering, and one line of CSS that she didn't completely understand but that worked.

Then she sent Hira a message, which she showed Bilal with enormous pride:

> *Thank you for your bug report. The menu on small screens covered the title. It is fixed now. Please test again on your mother's phone. If you find more bugs, please tell me the 4 things.*

> **Big question for you:** Hira's first message said only *broken!!!*. After four questions, her report was exact, useful and calm, and Ayesha fixed the bug in one evening. Hira didn't learn any new words. She just answered four questions. What does that tell you about the difference between a **bad** report and a **good** one? Is it language, or is it thinking?

---

## How to do today's practice

1. Do the exercises **in order**: 🟢 easy, 🟡 medium, 🟠 harder, 🔴 challenge.
2. For every report, check **Dan's four questions**.
3. For every disclosure, check the **"don't" list** and the **tone**.
4. Stuck for 10 minutes? Open [Hints.md](Hints.md), read **only** that hint, and try again.
5. Mark your work with [Answers.md](Answers.md), section **Day 4**. 1 mark each. Total: **20**.

---

## Section A: The parts of a bug report

**A1 🟢** Which **part** of a bug report is each line from? Choose: **title, environment, steps, expected result, actual result, frequency, evidence**.
(a) *Every time (6 out of 6).*
(b) *The page shows "Error 403: Forbidden".*
(c) *Chrome 125 on Windows 11, production, manager account.*
(d) *Screenshot and log line attached.*
(e) *The report downloads as a PDF.*
(f) *2. Click **Export**.*
(g) *TimeTrack: export fails for teams with more than 50 people*

**A2 🟢** Choose the **best** title, and say what's wrong with the others.
(a) *Bug in VPN*
(b) *VPN client: disconnects every 10 minutes on Windows 11 after update 5.2*
(c) *VPN NOT WORKING!!!*
(d) *Please fix the VPN, it's really annoying*

**A3 🟡** Rewrite these titles using the pattern ***component: what goes wrong, when / for whom***. Invent sensible details.
(a) *Error*
(b) *Login*
(c) *Security problem!!!*
(d) *HR app slow*

**A4 🟡** This environment section is missing **four** important things. What are they?
> *Environment: I was using the app on my computer this morning.*

**A5 🟡** Rewrite each **actual result** so that it says exactly what you saw. Invent sensible details.
(a) *It doesn't work.*
(b) *Something weird happens.*
(c) *It crashes.*
(d) *It's slow.*
(e) *The page is wrong.*

---

## Section B: Steps and results

**B6 🟢** Complete each step with the right verb: ***log in, go to, type, click, select, wait, upload***.
(a) ____ as a standard user.
(b) ____ **Settings > Security**.
(c) ____ `admin'--` in the **Username** field.
(d) ____ **Save**.
(e) ____ **Weekly** from the **Frequency** list.
(f) ____ a PDF file larger than 20 MB.
(g) ____ 30 seconds.

**B7 🟡** Rewrite this as **numbered steps to reproduce**.
> *So I went into the booking app and I was logged in as a normal user and I went to my bookings and clicked on one and changed the number at the end of the address bar from 1041 to 1040 and then I could see someone else's booking with their name and phone number.*

**B8 🟡** Write an **expected / actual** pair for each situation.
(a) A user clicks **Log out**, then presses the browser's **Back** button, and sees their account page again.
(b) A user uploads a `.exe` file to the "Upload your CV" form, and it's accepted.
(c) A user enters a wrong password ten times, and can still try again.

**B9 🟠** These steps don't work for the developer. Find the **missing step** or information in each.
(a) *1. Go to the Payslips page. 2. Click Download. 3. Error 500.*
(b) *1. Log in as a manager. 2. Go to Team > Search. 3. Click Search. 4. The database error appears.*
(c) *1. Open the email. 2. Click Report Phishing. 3. Nothing happens.* (It only happens with large attachments.)

**B10 🟠** **Severity or priority?** For each bug, suggest a **severity** (critical, high, medium, low) **and** a **priority** (fix now, this week, next release), with one reason each.
(a) The CEO's name is spelled wrong on the company home page.
(b) Any logged-in user can read every other user's payslip.
(c) An SQL injection exists on a test server that's switched off and not connected to any network.
(d) The "Forgot password" email takes ten minutes to arrive.

---

## Section C: Responsible disclosure

**C11 🟢** **True** or **false**? Correct the false ones.
(a) If your intentions are good, you can test any website you like.
(b) You should look for `/.well-known/security.txt` to find a security contact.
(c) It's fine to ask a company how much they'll pay, if you found the bug by accident.
(d) You should download a few files to prove that the data is really exposed.
(e) A vulnerability disclosure policy tells you how to report, and what you may test.

**C12 🟡** Rewrite each sentence in a **neutral, cooperative** tone.
(a) *Your website is a joke. Anyone can hack it.*
(b) *Fix this in 48 hours or I'll post it online.*
(c) *I found a HUGE vulnerability!!! What's the reward?*
(d) *Your developers clearly have no idea about security.*
(e) *I demand a reply today.*

**C13 🟡** Write a **"what I did and didn't do"** section (**four or five sentences**, past simple and present perfect) from these facts.
> *You saw the open folder once, on 22 May at about 20:15 UK time, in a search result. You didn't open any files. You didn't try other folders. You took one screenshot of the file list and blurred the customer names. You told your manager, for advice, but nobody else.*

**C14 🟠** Make these **impact** statements careful and honest. You haven't opened any files.
(a) *Your customers' passports have been stolen.*
(b) *Thousands of people's data is exposed.*
(c) *Hackers are definitely using this right now.*

**C15 🟠** Write a **first-contact** message (**under 70 words**, with a subject line) to a local gym that has no security contact. You've noticed, by accident, that their online booking page shows other members' full names and phone numbers in the page's source code. Don't include the details.

---

## Section D: Full reports

**D16 🟡** Rewrite each sentence so that it's about the **code**, not the **coder**.
(a) *You didn't check the file type, so anyone can upload anything.*
(b) *Whoever built this login page forgot about brute force.*
(c) *Your last update broke the export again.*
(d) *Obviously nobody tested this on a phone.*

**D17 🟡** Read this report. Does it answer **Dan's four questions**? For each question, write **yes** (and quote the answer) or **no** (and write what's missing).
> ***Title:** Visitor kiosk: printed badges show the previous visitor's name*
> ***Steps:** 1. At the reception kiosk, sign in as a visitor. 2. Print a badge. 3. Sign in as a second visitor within one minute. 4. Print a badge.*
> ***Actual:** the second badge shows the **first** visitor's name and company.*
> ***Frequency:** 3 out of 3 when the second sign-in is within one minute.*

**D18 🟠** Write the **security impact** section (**60 to 90 words**) for this bug, using **condition**, **effect** and **limits**.
> *Bug: in the expenses app, any employee can approve their own expense claims, by changing `approver=manager` to `approver=self` in the request. Needs: a staff account and a browser's developer tools. Effect: claims are paid without a manager seeing them. Limits: claims over £500 also need Finance approval, which isn't affected. Logs record every approval.*

**D19 🔴** Write a full **internal bug report** (**180 to 250 words**) for this bug, for Dan's team.
> *Notes: StaffHub 2.9.1, production. Edge 125, Windows 11, test account test.bilal02. 26 May, 11:05 UK time. On the "My details" page, the "Emergency contact" field accepts `<script>alert(1)</script>`. After saving, the script runs every time the page is opened by the user, AND when an HR manager opens the employee's record in the HR view (tested with HR test account, with Marta's approval). 3 out of 3. Risk: a malicious employee could run code in an HR manager's browser, which has access to all employee records. Suggested fix: encode output; validate input.*

**D20 🔴** Write a **disclosure report** (**150 to 220 words**) to the gym from C15, after their manager, Sam, replies: *Thanks. I'm the manager. What did you find?* Include: summary, the affected page, how you found it, two or three steps, impact (careful words), what you did and didn't do, a suggested fix, and next steps.

---

## Mark it

1. Open [Answers.md](Answers.md), section **Day 4**.
2. Mark each exercise in a different colour. Read the **reason** for every wrong answer.
3. Write your mark out of 20 in [PROGRESS.md](../PROGRESS.md).
4. Which section was hardest: the parts (A), steps and results (B), disclosure (C), or full reports (D)? Write it down.

## Checklist: tick when done

- [ ] Did Sections A, B, C and D.
- [ ] Checked Dan's four questions in every report.
- [ ] Checked the "don't" list and the tone in every disclosure.
- [ ] Marked my work and read the reasons.
- [ ] Wrote my mark in PROGRESS.md, and my hardest section.

## Skill tip

**Teach people how to report to you.** Like Ayesha with Hira: when people send you vague problem reports (*it's broken!!!*), don't get annoyed. Reply with the four questions. Even better, put them somewhere people will see them: a ticket template, the top of a channel, a sticky note. In a few weeks, the reports you receive will be better, and your work will be faster. Good reporting is a culture, and you can start it.

## Study tip

**Learn the XSS, IDOR and access-control words in English.** This week's examples used real vulnerability types: *SQL injection, cross-site scripting (XSS), insecure direct object reference (IDOR), broken access control, missing expiry*. For each one, write in your vocabulary notebook: the name, a one-sentence plain-English explanation, and one example from this course. These words will appear in your degree, your job interviews and your career.

---

## Connections: how today links to everything else

- **Days 1 to 3:** every exercise today comes from this week.
- **B10:** severity vs risk: **Week 9**.
- **D18:** cause, condition, effect: **Week 11**.
- **C15 and D20:** first contact by email: **Week 13**.
- **D19:** a real web vulnerability type (XSS). Your degree's web security modules use the same words.
- **Week 15:** summaries and sources: reading long reports, and writing short ones.

## End of English, Chapter 69

That night, Bilal did Marta's 20 questions. **20 out of 20.**

He checked the answers twice, the way he checked every version range now. Nothing wrong. Not one mark.

It was the first time.

He sat looking at the page for a while. He didn't feel like celebrating, exactly. He felt something quieter: like the moment when you finally understand a song you've heard a hundred times.

He sent Marta a photo of the page, with no message.

She replied at 22:15.

> *Good. Now write one for a bug that you **haven't** found yet. M.*

He read it three times before he understood. Then he smiled. She meant: *don't stop.* She meant: *the score is not the point.* She meant, possibly, that she was proud, but that she was Polish and fifteen years in England and would never say it in a text message.

He replied:

> *Title: Bilal: still makes mistakes with "the". Frequency: about 1 in 50. Severity: low. Priority: this week.*

A minute later:

> *Ha. Accepted. Fix in next release. M.*

---

## A word for you before you sleep

Twenty exercises on bug reports and responsible disclosure: titles, steps, expected and actual, severity and priority, careful impact, and neutral tone. Whatever your score, notice what Hira showed today: a good report isn't about difficult words. It's about answering four questions, in order, honestly. You'll write bug reports, findings and disclosures for the rest of your career, and the people who fix things will remember whether yours were the kind they could use. Tomorrow: the quiz.

---

## Notes (hard words explained)

No new grammar words today. From the story and the exercises:
- ***CSS:*** the language used to control how a web page looks: colours, fonts, layout and position.
- ***Kiosk:*** (here) a small computer with a screen in a public place, like a reception area, where people can sign in or get information.
- ***Cross-site scripting (XSS):*** a vulnerability where an attacker can make a website run their script in another user's browser.
- ***Brute force:*** trying many passwords, one after another, until one works.
- ***Encode output:*** a way of showing user text on a web page safely, so that it's displayed as text and never run as code.
