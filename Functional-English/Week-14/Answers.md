# English Week 14: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Many answers this week are your own writing: the examples here show **one** good way. Check yours against Dan's four questions and the "don't" list.

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** *Can I make it happen? What should happen? What happens instead? How bad is it?*

**2.** Examples: (a) *Payslips page: "Error 500" when downloading March payslips* (b) *VPN client: disconnects every 10 minutes since update 5.2* (c) *Public website: contact form allows HTML injection in the "Message" field*

**3.** Any five: the product **version**; **production** or **test**; **operating system** and version; **browser** and version; **account type / role**; **date and time** (with time zone); the **data** used.

**4.**
> *1. Log in to the HR app.*
> *2. Go to **My profile**.*
> *3. Change the phone number.*
> *4. Click **Save**.*
> *5. Refresh the page.*

**5.** *Expected: the profile shows the new phone number. Actual: the profile shows the old phone number again.*

**6.** (a) **priority** (b) **severity** (c) **priority** (the team or product owner).

**7.** (a) *The upload form doesn't check the file type.* / *The file type is not checked.* (b) *Since the last update, the search returns an error.* (or *Since release 3.4.1, ...*)

---

## Day 2: Revision questions

**1.** (a) *Telling the organisation privately about a vulnerability first, and giving them time to fix it before anything is made public.* (b) *A published policy that says how to report vulnerabilities, what you may test, and (often) that the organisation won't take legal action against people who follow the rules.* (c) *A disclosure programme that may pay rewards for valid reports.* (d) *The systems you're allowed to test in a programme.* (e) *A promise not to take legal action against researchers who follow the policy.*

**2.** Any five: access more data; download, keep or share data; test further without permission; ask for money; threaten; post publicly before it's fixed; exaggerate; send full details to a general address.

**3.** `https://their-site/.well-known/security.txt` (then a VDP page, then a search).

**4.** Example (about 50 words):
> ***Subject:** Security issue on your online shop: who should I report it to?*
> *Hello, I've noticed a security problem on your online shop that may expose some customer information. Could you tell me who I should report it to privately? I'll send the details to them directly. I'm not asking for anything in return. Kind regards, [name]*

**5.** (a) *I've found a security problem on your website that may expose some data.* (b) *I'm keeping this private. Could you let me know when it's fixed?* (c) (Don't ask. If there's a published bounty programme, follow its rules; otherwise, say: *I'm not asking for anything in return.*)

**6.** Example: *I **saw** the page once, on 17 May at about 19:40 UK time. I **did not open** any of the files. I **have not kept** any copies, except one redacted screenshot.*

**7.** (a) *The file names suggest the files **may** contain customers' payment details.* (b) *I'd consider this **serious**, because it **appears** to expose personal data publicly.*

---

## Day 3: Workshop

### Task 1: Jess's model

**(a)** Q1 (can I make it happen?) → **Steps to reproduce** (and the environment). Q2 (what should happen?) → **Expected result**. Q3 (what happens instead?) → **Actual result**. Q4 (how bad?) → **Security impact (High)**, with condition and effect.

**(b)** To avoid touching a real person's account and data. Testing on test accounts is safe, legal within the company's rules, and repeatable for the developer.

**(c)** **Component** (*StaffHub*) + **what goes wrong** (*password reset links never expire and can be reused*) + **when** (*after a password change*).

**(d)** It shows how **serious** and **wide** the bug is: not just *reusable once*, but *still working a week later*. It turns a small bug into a High one.

**(e)** **Condition:** *the attacker needs a user's old reset email*. **Effect:** *they can reset the password and take over the account, including bank details*. They're in the impact section because they **justify the severity**: they tell the reader exactly how worried to be.

**(f)** The **token values** in the log lines. They're secrets: anyone who read the ticket could use a valid token.

**(g)** Passive: *the link **is rejected*** / *a new password **can be set*** (the focus is on the system's behaviour). About the code: *a password reset link keeps working for ever* (the **link**, not *the developer forgot...*).

### Task 2: The bad HR-app report

**Problems (any eight):** vague, emotional title with exclamation marks; no component or condition in the title; no environment (version, browser, account, time); no steps; *broken*, *does something weird* (no actual result); no expected result; *I think anyone can see...* (a guess, not tested or not explained); *massive security hole* (emotion, not impact); blame (*Someone obviously didn't test this*); *ASAP, really bad* (pressure, not facts); two unrelated bugs in one report (the logo); no evidence; no frequency.

**Title (example):** *HR app: uploaded documents can be opened by other users through the document link*

**Five questions the developer must ask:** *Which version and browser? Which account type? What exactly did you do (steps)? What did you see: whose document, and how? Did it happen every time?* (Also: *Which document type? When?*)

**The logo:** a separate report (low severity), or a quick message to the team. Never in the same ticket as a security bug.

### Task 3 and Task 4: The NorthShare report (example, about 250 words)

> ***Title:** NorthShare: "Internal only" links can be downloaded without login via the /download route*
>
> ***Environment:** NorthShare 4.2.3, production. Chrome 125 on Windows 11. Tested 21 May, 10:15 to 10:30 UK time, with Marta Nowak's approval, using my own test files only.*
>
> ***Summary:** files shared as "Internal only" correctly ask for a login on the /view link, but can be downloaded by anyone, with no login, on the /download link.*
>
> ***Steps to reproduce:***
> *1. Log in to NorthShare and upload a test file.*
> *2. Click **Share**, select **Internal only**, and copy the link (`https://northshare.example/files/<id>/view`).*
> *3. Open a private browser window (not logged in).*
> *4. Open `https://northshare.example/files/<id>/download`.*
>
> ***Expected result:** NorthShare shows the login page.*
> ***Actual result:** the file downloads immediately, with no login.*
>
> ***Frequency:** every time (3 out of 3 with a text file; also with a PDF).*
>
> ***Security impact (High):***
> *- **Condition:** the attacker needs the link. The id is 32 random characters, so it's very hard to guess, but staff often paste these links into emails and tickets, believing that "Internal only" protects them.*
> *- **Effect:** anyone who gets a link can download the file without a Northstar account. This may include budgets, HR files and contracts.*
>
> ***What I tested:** only my own two test files. I did not try any other users' files or guess any ids.*
>
> ***Evidence:** screenshots of steps 2 and 4 (ids redacted).*
>
> ***Suggested fix:** apply the same access check on the /download route as on /view.*

### Task 5: Model answers to Dan

- *"The ids are random. Is this really High?"* → *Nobody needs to guess them: people forward these links every day, believing "Internal only" protects them. Anyone who gets one can download the file.*
- *"Did you try it on anyone else's files?"* → *No. Only my own two test files, with Marta's OK.*

---

## Day 4: Practice exercises

### Section A: The parts of a bug report

**A1.** (a) **frequency** (b) **actual result** (c) **environment** (d) **evidence** (e) **expected result** (f) **steps** (g) **title**

**A2.** **(b)**. (a) vague: what bug? (c) capitals, emotion, no detail. (d) a request and a feeling, not a description.

**A3.** Examples:
(a) *Payslips page: "Error 500" when downloading payslips older than six months*
(b) *Login page: users with an apostrophe in their surname can't log in*
(c) *Contact form: script in the "Message" field runs in the admin's browser (stored XSS)*
(d) *HR app: employee search takes over 30 seconds for names with fewer than three letters*

**A4.** Any four: the **app version**; **production or test**; the **operating system** and **browser** (with versions); the **account type**; the **exact time** (*this morning* is vague) with time zone.

**A5.** Examples:
(a) *The page shows "Error 500: Internal Server Error".*
(b) *The table shows other users' names instead of mine.*
(c) *The app closes without a message, and reopens on the home screen.*
(d) *The search takes 45 seconds to show results (usually under 2 seconds).*
(e) *The total shows £0.00 instead of £120.00.*

### Section B: Steps and results

**B6.** (a) ***Log in*** (b) ***Go to*** (c) ***Type*** (d) ***Click*** (e) ***Select*** (f) ***Upload*** (g) ***Wait***

**B7.**
> *1. Log in to the booking app as a standard user.*
> *2. Go to **My bookings**.*
> *3. Click any booking.*
> *4. In the address bar, change the booking number at the end of the URL (for example, from `1041` to `1040`).*
> *5. Press Enter.*
> ***Actual result:** another user's booking is shown, including their name and phone number.*

**B8.** Examples:
(a) *Expected: the browser shows the login page. Actual: the browser shows the account page, with the user's details.*
(b) *Expected: the form rejects the file with a message such as "Only PDF and Word files are allowed". Actual: the form accepts the `.exe` file.*
(c) *Expected: the account locks after five wrong passwords. Actual: the user can keep trying after ten wrong passwords.*

**B9.** (a) Missing: **log in** first (which account?), and **which** payslip. (b) Missing: **what to type** in the search field before clicking **Search** (for example, `O'Brien`). (c) Missing: the **condition**: *Open an email **with an attachment over 10 MB***.

**B10.** Examples (other reasonable answers are fine):
(a) Severity **low** (it's a typo); priority **fix now** (very visible, embarrassing).
(b) Severity **critical/high** (anyone can read personal and financial data); priority **fix now**.
(c) Severity **high** (technically serious); priority **next release** (not reachable; switched off).
(d) Severity **low/medium** (annoying, slows resets); priority **this week** or **next release**.

### Section C: Responsible disclosure

**C11.** (a) **False.** Good intentions don't give you permission. Only test what you're authorised to test. (b) **True.** (c) **False.** Never ask for payment for an accidental discovery: it can look like extortion. (d) **False.** Don't access more data than you need to see the problem. (e) **True.**

**C12.**
(a) *I've found a security problem on your website that could allow someone to access data.*
(b) *I'm keeping this private. Could you let me know when it's fixed?*
(c) *I've found a security issue on your site, and I'd like to report it.*
(d) (Delete it. Describe the problem, not the people.)
(e) *I'd be grateful for a reply when you can.*

**C13.** Example:
> *I saw the open folder once, on 22 May at about 20:15 UK time, in a search result. I did not open any of the files, and I did not try any other folders. I took one screenshot of the file list and blurred the customer names. I have not shared this with anyone except my manager, for advice.*

**C14.**
(a) *The file names suggest that the folder **may** contain scans of customers' passports.*
(b) *The folder **appears** to contain files for many customers. I haven't opened any, so I can't say how many people are affected.*
(c) *Because the page appears in search results, **anyone** who searched could find it.*

**C15.** Example (about 60 words):
> ***Subject:** Security issue on your website: who should I report it to?*
> *Hello,*
> *I've noticed, by accident, a security problem on your online booking page that may expose some members' personal information. Could you tell me who I should report it to privately? I'll send them the details directly. I'm not asking for anything in return.*
> *Kind regards,*
> *[name]*

### Section D: Full reports

**D16.**
(a) *The upload form doesn't check the file type, so any file can be uploaded.*
(b) *The login page doesn't limit wrong password attempts.*
(c) *Since the last update, the export fails.* (or *Since release X, ...*)
(d) *On phones, [describe the bug].* (Just describe it.)

**D17.** Q1 (can I make it happen?): **yes**: the steps, with the condition *within one minute*. Q2 (what should happen?): **no**: there's no **expected result** (*the second badge shows the second visitor's name*). Q3 (what happens instead?): **yes**: *the second badge shows the first visitor's name and company*. Q4 (how bad is it?): **no**: there's no **impact** or **severity** (for example: *visitors could walk around with the wrong name; the visitor log may be wrong for security checks*). Also missing: environment.

**D18.** Example (about 80 words):
> ***Security impact (Medium):***
> *- **Condition:** any employee with a staff account and a browser's developer tools can change `approver=manager` to `approver=self` in the request.*
> *- **Effect:** they can approve their own expense claims, which are then paid without a manager seeing them.*
> *- **Limits:** claims over £500 still need Finance approval, which isn't affected, and every approval is recorded in the logs, so misuse could be found later.*

**D19.** Example (about 220 words):
> ***Title:** StaffHub: stored XSS in "Emergency contact" field runs in HR managers' browsers*
>
> ***Environment:** StaffHub 2.9.1, production. Edge 125 on Windows 11. Test accounts `test.bilal02` (staff) and an HR test account. 26 May, 11:05 UK time. HR test approved by Marta Nowak.*
>
> ***Steps to reproduce:***
> *1. Log in as a standard staff user.*
> *2. Go to **My details**.*
> *3. In **Emergency contact**, type `<script>alert(1)</script>`.*
> *4. Click **Save**.*
> *5. Log in as an HR manager and open that employee's record in the HR view.*
>
> ***Expected result:** the field shows the text `<script>alert(1)</script>` as plain text.*
> ***Actual result:** the script runs (an alert box appears) when the employee opens **My details**, and when the HR manager opens the record.*
>
> ***Frequency:** every time (3 out of 3).*
>
> ***Security impact (High):***
> *- **Condition:** any employee with a StaffHub account.*
> *- **Effect:** they could run their own code in an HR manager's browser, which has access to all employee records.*
>
> ***What I tested:** only test accounts. I used a harmless alert, not any real script.*
>
> ***Suggested fix:** encode the field when it's displayed, and validate the input when it's saved.*

**D20.** Example (about 190 words):
> ***Subject:** Details of the security issue on your booking page*
>
> *Hi Sam,*
>
> *Thank you for replying. Here are the details.*
>
> ***Summary:** your online booking page sends other members' full names and phone numbers to every visitor's browser. They're not shown on the screen, but anyone can see them in the page's source code.*
>
> ***Affected page:** the class booking page on your website.*
>
> ***How I found it:** by accident, on 22 May, while booking a class. I noticed a long list in the page while my browser was loading it slowly.*
>
> ***Steps:***
> *1. Open the class booking page.*
> *2. Right-click and choose **View page source**.*
> *3. Search for the word "phone".*
>
> ***Impact:** anyone who visits the page could collect members' names and phone numbers. This may affect everyone who has booked a class.*
>
> ***What I did and didn't do:** I looked at the source once, to understand what I'd seen. I didn't copy or keep any of the data, and I haven't shared it with anyone.*
>
> ***Suggested fix:** only send the information each visitor needs (for example, the number of free places), not other members' details.*
>
> *I'm keeping this private. Could you let me know when it's fixed?*
>
> *Kind regards,*
> *[name]*

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1. (c)** Component + what goes wrong + when/for whom.
**2. (c)** Exact: what you saw.
**3. (b)** Imperative, one action, exact.
**4. (b)** How soon.
**5. (b)** Stop, don't open anything, find the right contact.
**6. (b)** `/.well-known/security.txt`.
**7. (c)** The **field** is the subject.
**8. (b)** Careful words for what you haven't confirmed.

### Part B (2 marks each)

**9.** (1 each) Examples: (a) *Reports page: "Error 500" when exporting last month's report* (b) *HR app: any user can open other employees' documents by changing the document ID*

**10.** (2)
> *1. Log in as a standard user.*
> *2. Go to **Reports**.*
> *3. Select last month.*
> *4. Click **Export**.*
(½ mark off if the error is written as a step instead of as the actual result.)

**11.** (2) *Expected: after logging out, the Back button shows the login page. Actual: the Back button shows the account page, including the user's bank details.*

**12.** (1 each) (a) *I've found a security problem on your website. I'd recommend fixing it as soon as you can.* (b) *I'm keeping this private, and I'm not asking for anything in return.*

**13.** (2) Example: *I saw the page once, on 27 May at 21:10. I did not click any links on it. I took one screenshot and blurred the names, and I have not kept any other copies.*

### Part C (6 marks)

**14.** Example (about 190 words):
> ***Title:** Expenses app: any staff member can open other employees' receipts by changing the receipt number*
>
> ***Environment:** Expenses app 1.7.2, production. Firefox 126 on Windows 11. Test account `test.bilal03`. 28 May, 14:20 UK time. Tested with Marta Nowak's approval.*
>
> ***Steps to reproduce:***
> *1. Log in as a standard staff user.*
> *2. Upload a receipt.*
> *3. Click **Download receipt**. The URL is `https://expenses.northstar.example/receipts/<number>.pdf`.*
> *4. In the address bar, reduce `<number>` by one, and press Enter.*
>
> ***Expected result:** the app shows "Access denied".*
> ***Actual result:** another employee's receipt opens, showing their name, the amount, and the last four digits of their card.*
>
> ***Frequency:** every time (3 out of 3 with nearby numbers).*
>
> ***Security impact (High):***
> *- **Condition:** any logged-in staff member (about 400 people use the app). Receipt numbers go up by one, so they're easy to guess.*
> *- **Effect:** they can read other employees' receipts and partial card details.*
>
> ***What I tested:** my own receipt and one other, then I stopped.*
>
> ***Evidence:** screenshot (personal details redacted).*
>
> ***Suggested fix:** check that the receipt belongs to the logged-in user or that the user is their manager.*

Use the six marking points. Check especially: the steps are exact and use `<number>`; the expected/actual pair is clear; the condition explains **why** it's easy to exploit (sequential numbers); no real personal data.
