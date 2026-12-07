# English Week 14: Hints for the Practice Exercises

Open this file only when you've been stuck on an exercise for **10 minutes**. Read **only** the hint for that exercise, then close this file and try again.

---

## Section A: The parts of a bug report

**A1.** A numbered imperative → steps. A browser and version → environment. *every time* → frequency. *should / what normally happens* → expected. What you saw → actual. Attachments → evidence. *component: problem* → title.

**A2.** Pattern: component + what goes wrong + when / for whom. Look for capitals, feelings and vague words in the others.

**A3.** Ask: *Which part of the system? What exactly goes wrong? For whom, or when?* (a) Which page? Which error? (c) Which vulnerability type, in which component? No exclamation marks.

**A4.** Day 1, Part 2: version, production or test, OS and browser (with versions), account type, exact date and time (with time zone), data.

**A5.** Replace each feeling with what you **saw**: an error message (in quotes), a number, a blank page, a frozen screen for *N* seconds, a wrong value (*shows £0.00 instead of £120.00*).

---

## Section B: Steps and results

**B6.** One verb each. *log in as*; *go to* (a menu path); *type* (exact text); *click* (a button); *select* (from a list); *upload* (a file); *wait* (a time).

**B7.** Start with *Log in*. One action per step. Use the exact numbers (1041, 1040) or a placeholder. The last line is the **actual result**, not a step.

**B8.** Expected: what a secure, working system should do (present simple or *should*). Actual: what happens instead.

**B9.** (a) Who is logged in? Which payslip? (b) What did they **type** before clicking Search? (c) The condition that makes it happen (the attachment size) is missing.

**B10.** Severity = how bad technically. Priority = how soon (a business decision). They can be different: think about who sees it, and whether it's reachable.

---

## Section C: Responsible disclosure

**C11.** Three are false. Think about the law (Day 2, Part 1), payment, and accessing more data (Part 2).

**C12.** Day 2, Part 6. Remove insults, threats, capitals and demands. Say what you found, calmly. Thank them. Ask, don't demand.

**C13.** Past simple for single actions (*I saw, I took*). Present perfect for the state now (*I have not opened, I have not shared*). Start with the time you saw it.

**C14.** You haven't opened any files, so you **don't know** what's in them. Use *the file names suggest, may include, appears to, anyone who found it could*.

**C15.** Subject: *Security issue on your website: who should I report it to?* Short. Calm. No details. Ask for the right person. *I'm not asking for anything in return.*

---

## Section D: Full reports

**D16.** Make the **system** the subject, or use the passive: *The upload form doesn't check...* / *The file type is not checked...* For (d): just describe the bug on phones.

**D17.** Q1 (can I make it happen?) → steps. Q2 (what should happen?) → is there an expected result? Q3 (what happens instead?) → actual. Q4 (how bad?) → is there any impact or severity?

**D18.** **Condition:** what does the attacker need? **Effect:** what can they do? **Limits:** what stops it being worse? (the £500 rule, the logs). End with a severity and a reason.

**D19.** Title: *StaffHub: stored XSS in "Emergency contact" runs in HR managers' browsers*. Environment from the notes. Steps: log in, go to My details, type the payload, save, open as HR. Expected: the text is shown as text. Actual: the script runs. Impact: condition (any employee) + effect (HR's browser, all records). Say that the HR test was approved.

**D20.** Follow the table in Day 2, Part 5. Steps: open the booking page, view the page source, search for a word such as *phone*. Impact: careful words. **What I did and didn't do** is essential. Suggested fix: don't send other members' details to the browser. Next steps: *I'm keeping this private; please let me know when it's fixed.*
