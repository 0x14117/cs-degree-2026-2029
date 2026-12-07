# English Week 17: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Most answers this week are your own writing: the examples show **one** good way. Check yours with three questions: *Is every word as big as the evidence, and no bigger? Can both readers find what they need? What's the decision?*

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** **The executive**: *Are we safe? What's the biggest risk? What does it cost? What do you need from me?* **The engineer**: *What exactly is wrong? Where? How do I reproduce it? How do I fix it?* (Any two each.)

**2.** Executive summary → scope and methodology → summary of findings → detailed findings → recommendations → appendices.

**3.** **Written last**, because you can't summarise findings and recommendations you haven't written yet. **Read first**, because busy readers (often the most senior ones) read only that page.

**4.** **(b)**. (a) describes a section; (c) says nothing specific.

**5.** (a) *An attacker was able to move from one computer to the server that controls all staff accounts.* (b) *We found no evidence that any data was stolen.*

**6.** Example: *Because staff reuse their work passwords on personal websites, there is a risk that a password stolen from one of those websites could be used to log in to our systems, which could lead to stolen data or fraud.*

**7.** ***Rose by 9 percentage points.*** The difference between two percentages is measured in **percentage points**. *Rose by 9%* would mean 82% × 1.09 ≈ 89.4%, which isn't what happened.

---

## Day 2: Revision questions

**1.** Any eight: ID, title, severity (with basis), status, affected asset, description, impact, likelihood/conditions, evidence, recommendation, references. A finding usually adds a **justified severity**, a **business impact** and a **recommendation**.

**2.** Examples: (a) *SQL injection in the staff directory search allows a logged-in user to read the whole HR database.* (b) *HR system: admin accounts have no MFA and no lockout* (or whatever the evidence shows: the title must match it). (c) *File server FS-02's admin page can be reached from the guest Wi-Fi.*

**3.** (a) **observed** (b) **inferred** (c) **not confirmed** (and out of scope).

**4.** Example: *The tester was able to reset a test user's password using a predictable reset link. An attacker who knows a user's email address could use the same method to take over that user's account.*
*Reason:* not *hackers*, not *trivially*, not *any account* (only one test account was tested), but the risk is still clear.

**5.** **Raise:** no login needed; reachable from the internet; sensitive or regulated data; many records; easy to automate; exploited in the wild. **Lower:** login or special access needed; internal only; limited or low-sensitivity data; needs the victim to do something; strong compensating controls. (Any three each.)

**6.** Example: ***Short term (within 7 days):** the IT team should increase the minimum password length to 12 characters and turn on lockout after 10 failed attempts. **Long term:** enable MFA for all staff accounts by September.*

**7.** *We recommend **enabling** MFA on all admin accounts.* or *We recommend **that** the team **enable** MFA on all admin accounts.*

---

## Day 3: Workshop

### Task 1: Marta's model finding

**1.** The **title**: *The admin interface of file server FS-02 can be reached from the guest Wi-Fi network.* (A finding title is its verdict.)

**2.** *Likelihood: unlikely, because a valid admin password is still required.* The condition (a password) reduces the likelihood, even though the impact is significant.

**3.** Any two: *It appears to have been removed...*; *the change record does not say why*; *We did not attempt to log in.*; *We found no evidence that the interface was accessed...*

**4.** *We found no evidence that the interface was accessed from the guest network...* It tells the board this is a **weakness**, not a **breach**: there's no data loss to report, and the response can be proportionate.

**5.** The record doesn't say who, or why: the finding reports what is **known**. This is **honest** passive (*we don't know who*), and the finding says so openly (*the change record does not say why*). The long-term recommendation fixes it: *record the reason for every firewall change.*

**6.** The **cause**: a monthly automated test and a reason for every change stop the same thing happening again, whoever changes the firewall.

### Task 2: The bad finding

**1.** Problems (any ten):
- **Title:** capitals; *MASSIVE*; *!!!*; no system named; no impact.
- **Severity:** *Critical* with no basis; is the HR system reachable from the internet? Is there MFA? Unknown.
- **Blame:** *The IT team failed to configure...*
- **Exaggeration:** *extremely vulnerable; trivially easy; hackers can easily get into every account; a complete disaster waiting to happen*.
- **Observed vs inferred:** only two facts are observed; the rest are opinions presented as facts.
- **Missing information:** which system and version; how many accounts; MFA or not; reachable from where; evidence of attack or not; who checked; the business impact (what data is in the HR system).
- **Recommendation:** vague (*improve, best practice*); *ASAP*; no owner, no date, no levels.
- **Tone:** emotional, informal (*hackers, disaster*).

**2.** Observed: *The minimum password length is 6 characters and there is no lockout.* and *We checked the settings on 24 June.* Everything else is opinion or inference.

**3.** Examples: *Is MFA turned on? Can the system be reached from the internet, or only internally? How many accounts are there, and do any have admin rights? Is there any evidence of password-guessing in the logs?* (Also: *What data does it hold?*)

**4.** Title: *HR system allows 6-character passwords and has no lockout after failed logins.*
Recommendation: ***Short term (by 10 July):** the IT team should set a minimum password length of 12 characters and lock accounts for 15 minutes after 10 failed attempts. **Long term:** enable MFA for all HR system accounts, and add HR system login failures to SOC monitoring.*

### Task 3: Plan

**1.**

| Observed (confirmed) | Inferred risk | Not confirmed / not tested |
|---|---|---|
| 23 accounts, 11 suppliers; all VPN; 7 file shares; 9 no expiry; 4 no MFA; 6 inactive 90+ days, still enabled, 2 for ended contracts; no logins on the 6 (1 Apr–25 Jun); no policy, request form has no end date or owner; 7 May incident | an attacker could use a forgotten or shared supplier account to get into the network and the file shares; could lead to theft of data and a reportable breach | Harbourline accounts **appear** to be shared (logins from two cities); not confirmed |

**2.** Example: *9 accounts have no expiry date → they stay active after the supplier no longer needs them → nobody notices if someone else uses them (as on 7 May) → an attacker could use one to reach the network and file shares → data could be stolen, causing a reportable breach and loss of customer trust.*

**3.** Example: *Likelihood: **likely**: a similar account was misused in May, and six forgotten accounts are still enabled. Impact: **significant**: all supplier accounts reach the network, and seven reach file shares.* Severity: **High**.

**4.** *The process for creating supplier accounts does not ask for an end date, an owner or MFA, and there is no regular review.*

**5.** Best: ***Supplier accounts are created without end dates, owners or a requirement for MFA.*** (Bilal's.) Others: *Supplier accounts have no end date or regular review, and some have no MFA.* ❌ *Supplier access is a critical security failure* (bigger than the evidence; no detail).

### Task 4: Example finding (about 320 words, not counting the title and the severity, status and asset lines)

> **Q2-F02: Supplier accounts are created without end dates, owners or a requirement for MFA**
>
> **Severity:** High *(Northstar risk scale. Likelihood: likely, because a similar account was misused in May and six unused accounts are still enabled. Impact: significant, because every supplier account can reach the internal network.)*
> **Status:** Open
> **Affected assets:** 23 accounts in the "Suppliers" directory group; VPN; file shares FS-01 and FS-03
>
> **Description**
> Supplier accounts are created by the Infrastructure team when any Northstar manager requests one by email. The current process does not ask the requester for an end date, an owner or MFA; every account was created exactly as requested. There is no regular review of supplier accounts, and no written policy.
>
> **Impact**
> Accounts that nobody uses or checks could be used by an attacker to get into our network without being noticed, as happened on 7 May. This could lead to the theft of company or customer data and a reportable breach.
> All 23 supplier accounts can use the VPN, and 7 can also open file shares. Nine have no end date, four have no MFA, and six have not been used for more than 90 days but are still enabled, including two for suppliers whose contracts have ended.
> We found no logins to the six inactive accounts between 1 April and 25 June.
>
> **Evidence**
> - Review of the directory export of 22 June and VPN and directory logs for 1 April to 25 June (Bilal Khan, SOC; Owen Price, Infrastructure).
> - Incident IR-2026-014 (7 May): `vendor-remote01`, with no MFA and no end date, was used from an unknown address.
> - Two accounts for one supplier appear to be shared by several of its staff (logins from two cities within an hour). This has not yet been confirmed.
>
> **Recommendation**
> - **Short term (by 10 July):** Infrastructure should disable the six inactive accounts, and enable MFA on the four accounts without it. The SOC should confirm with Harbourline Facilities whether its accounts are shared.
> - **Long term (by August):** we recommend adopting a supplier access policy: every account has a named Northstar owner, an end date of no more than 12 months, and MFA, and owners confirm their accounts every three months.
>
> **References:** IR-2026-014; Helmsby (2026) found that an account without MFA was involved in 31 of the 52 incidents its customers reported in 2025.

### Task 5: Model answers

- *"Has anyone actually got in through one of these accounts?"* → *"Yes, once. In May, someone used an old supplier account with no MFA. We stopped it within nine hours, and nothing was taken. Six more accounts are in a similar state today."*
- *"Is it really necessary?"* → *"Yes, I think it is. The review is a list of names that each manager confirms or removes, four times a year. Ravi's team estimates ten minutes per manager. One forgotten account was enough in May."*

---

## Day 4: Practice exercises

### Section A: Report structure and the executive summary

**A1.** (a) **T** (b) **E** (c) **B** (d) **T** (e) **E** (f) **B**

**A2.** Title page and document control → executive summary → scope and methodology → summary of findings → detailed findings → recommendations → appendices.

**A3.** (b) and (d) are verdicts. Examples for the others: (a) *Remote access is generally well controlled, but three VPN accounts belong to people who have left.* (c) *Remote access is secure for staff, but supplier access is not reviewed.*

**A4.** Examples:
(a) *Within two hours, an attacker could move from one infected computer to the server that controls every staff account.*
(b) *We found no evidence that any data was stolen.*
(c) *Our email settings allowed criminals to send emails that appeared to come from our own address.* (or *...this has now been fixed*, if true)
(d) *We now contain attacks in under an hour and a half, compared with more than six hours before.*
(e) *A serious flaw in a system we can reach from the internet could let an attacker take control of it without a password.*

**A5.** Examples:
(a) *Because laptops are not encrypted, there is a risk that a lost or stolen laptop could expose the data on it, which could lead to a reportable breach and a fine.*
(b) *Because Finance approves payments based on email requests alone, there is a risk that a fake email could lead to a payment to a criminal, which could cost the company money that is unlikely to be recovered.*

### Section B: Numbers and trends

**B6.** (a) **from**, **to** (b) **by** (c) **to**, **compared with** (d) **by**

**B7.** (a) ❌ *an increase of **9 percentage points*** (b) **correct** (c) ❌ 187/612 ≈ 31%: ***almost a third*** (d) ❌ 612/112 ≈ 5.5: ***more than five times as many*** (or *increased more than fivefold*).

**B8.** Example: *Our security improved between Q1 and Q2. Incidents fell from three to two, and the share of accounts without MFA halved, from 18% to 9%. We now install almost nine in ten critical patches within two weeks, compared with about six in ten in Q1.*

**B9.** Examples: (a) *critical patches installed within 14 days rose from 61% to 88%* (b) *a vulnerability that could let an attacker take control of the server without a password* (c) *phishing reports rose from 112 to 612* (or *more than fivefold*) (d) *2 incidents, compared with 3 in Q1*

**B10.** Example chain: *6-character passwords and no lockout* → *an attacker could try thousands of passwords until one works* → *they could log in as a member of staff* → *they could see salaries, bank details and sickness records.*
For a board: *An attacker inside our network could guess a staff password for the HR system and see salaries, bank details and sickness records.* (Include *inside our network* if the system is internal: it keeps the chain true.)

### Section C: The language of findings

**C11.** (a) **O** (b) **I** (c) **N** (d) **O** (e) **I** (f) **N**

**C12.** Examples:
(a) *Cross-site scripting in the support ticket form allows a customer to run scripts in a support agent's browser.*
(b) *Email: an attacker with one staff password could read that user's mailbox, because MFA is not required* (match it to the evidence).
(c) *Web server runs Apache 2.4.49, which has a known path traversal vulnerability.*
(d) *SharePoint: the Finance site can be read by all staff, not only Finance.*

**C13.** Examples:
(a) *A logged-in customer was able to open another customer's invoice by changing the invoice number in the URL. Any customer could use this to read other customers' invoices.*
(b) *One firewall rule allows remote desktop connections from the internet to the test server TST-03.*
(c) *The HR database has not been backed up for 41 days, because the backup job is failing. If the server failed, up to six weeks of HR data could be lost.*

**C14.** Example: ***Severity: Low.** The error messages show the database server's name and version, which could help an attacker plan an attack. However, the intranet is only reachable from the office network or the VPN, and no passwords or personal data are shown.* (Medium is acceptable **if** the basis is clear.)

**C15.** Examples:
(a) ***Short term (by 17 July):** we recommend **testing** that the HR database backup can be restored, and fixing the failing job. **Long term:** the IT team should set up an alert when any backup fails, and test a restore every month.*
(b) ***Short term:** set a minimum password length of 12 characters and turn on lockout after 10 failed attempts. **Long term:** enable MFA for all accounts, and offer staff a password manager.*

### Section D: Full tasks

**D16.** (a) *The application does not check user permissions.* (b) *The process for creating accounts does not require an end date.* (c) *Logging was disabled on [date], and there was no alert when this happened.*

**D17.** (a) *We found no evidence that any emails were sent or deleted, or that any inbox rules were created.* (b) *Invoices, orders and passwords were tested and were not affected: each returned "403 Forbidden".*

**D18.** Example:
> ***Fourteen of our internet-facing systems no longer receive security updates, so we can't fully protect them.*** *Three of these can be reached in ways that attackers often use, which makes them our most urgent technical risk. **We ask the board to approve £7,500 for contractor support, so that all fourteen can be replaced in Q3 instead of Q4.***

**D19.** Example (about 170 words):
> ***Executive summary: email security, January to June 2026***
>
> *This report reviews email security at Northstar for the first half of 2026.*
>
> ***Overall, staff now report phishing quickly and we stop most attacks early, but 9% of accounts still have no MFA.***
>
> - *Staff reported 612 suspicious emails in Q2, more than five times as many as in Q1. Almost a third were real attacks, mostly fake invoices. We now deal with each report in about 10 minutes, compared with 45 before.*
> - *Two staff accounts were taken over by attackers. Both were recovered within 40 minutes, and no data was lost.*
> - *Since May, criminals can no longer send emails that appear to come from our own address.*
>
> ***We recommend:** (1) MFA for the remaining 9% of accounts by September (£6,000); (2) phishing training for Finance every quarter (£1,200 a year); (3) a two-person check on any change to supplier bank details, adopted by Finance by August (no cost).*
>
> ***Decision needed from the board:** approval of £7,200 for recommendations 1 and 2.*

**D20.** Example (about 200 words, not counting the title and the three lines under it):
> **F-07: HR system allows short passwords and has no lockout, and staff accounts have no MFA**
>
> **Severity:** High *(Impact: significant: salaries, bank details and sickness records. Likelihood: possible: the system is only reachable from the office network and the VPN.)*
> **Status:** Open
> **Affected asset:** PeopleDesk 4.3 (internal HR system), 420 staff accounts
>
> **Description**
> The HR system accepts passwords of 6 characters with no complexity rules, and does not lock accounts after failed logins. MFA is enabled for the 3 admin accounts but is not available for staff accounts. The system supports both lockout and MFA; lockout is turned off, and MFA requires an extra licence.
>
> **Impact**
> Someone with access to our network could guess a staff member's password and read that person's salary, bank details and sickness records. This would be a serious personal data breach and could enable payroll fraud.
> We found no evidence of password guessing: between 1 April and 30 June, no account had more than 5 failed logins in a day.
>
> **Evidence**
> On 1 July, using a test account, we entered 50 wrong passwords in 2 minutes. The account was not locked, and the SOC received no alert. Real staff passwords were not tested (out of scope).
>
> **Recommendation**
> - **Short term (by 17 July):** the IT team should turn on lockout after 10 failed attempts, set a minimum length of 12 characters, and send failed-login alerts to the SOC.
> - **Long term (by October):** we recommend buying MFA licences for all staff accounts (£2 per user per month, about £10,000 a year).

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1.** (b) **2.** (c) **3.** (b) **4.** (b) **5.** (c) **6.** (c) **7.** (c) **8.** (b)

### Part B (2 marks each)

**9.** (a) *We found no evidence that any data was stolen.* (b) *A serious flaw could let an attacker take control of our VPN gateway from the internet, without a password.* (1 each)

**10.** Example: *Because the HR database's backups are stored on the same server as the database, there is a risk that one failure or attack could destroy both, which could lead to the permanent loss of HR records.*
1 mark: all three parts; 1 mark: the impact is in business terms and the certainty is honest (*could*).

**11.** Example: *The average time to install critical patches more than halved, from 30 days in Q1 to 14 days in Q2.*
1 mark: *from... to* correct; 1 mark: an accurate comparison (*more than halved* or *fell by more than half*; ❌ *halved* exactly is acceptable if you write *about*).

**12.** Example: *A logged-in member of staff was able to read another employee's payslip by changing a number in the URL. Any member of staff could use this to read colleagues' payslips.*
1 mark: no *hackers / trivially / everyone's*, the observed part is accurate; 1 mark: the risk is still clear (not understated).

**13.** Example: ***Short term (by 14 July):** we recommend alerting the SOC whenever an admin account logs in from a new country or outside working hours. **Long term:** the SOC should review admin login alerts every week and adjust the rules each quarter.*
1 mark: specific and in two levels; 1 mark: grammar (*recommend + -ing* or *that + base verb*).

### Part C (6 marks)

**14.** Example (about 140 words):
> ***Title:** The Marketing "Campaigns" folder on FS-01, which includes a customer mailing list, can be read and changed by all staff*
>
> ***Severity:** Medium (Impact: moderate: personal data of 2,300 customers. Likelihood: possible: only staff can reach FS-01, and there is no sign of misuse.)*
>
> ***Impact:** Any member of staff could open, copy or change campaign plans and a spreadsheet of 2,300 customer names and email addresses. Copying or misusing the list could be a personal data breach under UK GDPR. File access logs for 1 April to 5 July show no access to the spreadsheet from outside Marketing.*
>
> ***Recommendation:***
> - ***Short term (by 10 July):** the Infrastructure team should limit the folder to the 14 Marketing staff.*
> - ***Long term:** we recommend naming an owner for FS-01 permissions and reviewing permissions on all shared folders every six months, especially after migrations.*

Use the six marking points. *High* is acceptable for severity **if** the basis is clear and honest. The cause (permissions copied during the 2024 migration, no owner) should shape the long-term recommendation.
