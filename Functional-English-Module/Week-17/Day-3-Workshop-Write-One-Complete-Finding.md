# English Week 17, Day 3: Workshop: Write One Complete Finding

**Type:** Workshop (practical)
**Time:** about 1 hour 40 minutes
**You need:** your English notebook, two highlighters, a timer, your phone (to record yourself), Days 1 and 2 open

---

## Yesterday, today, tomorrow

- **Yesterday:** **the finding**: title, severity with a basis, description, impact for two readers, evidence, and recommendations in two levels. Observed vs inferred verbs. Calderbrook's *Critical: all customer data* became *High: customer users can view other customers' contact details*, and Dan fixed it in forty minutes.
- **Today:** the workshop. You'll study a model finding, repair a bad one, turn a page of review notes into a plan, and then write **one complete finding** for the Q2 report: a finding that the board and the engineers can both trust. Then you'll present it out loud in 45 seconds.
- **Tomorrow:** 20 practice exercises.

## Our story: Nine accounts (English, Chapter 83)

On Monday morning, Priya called Bilal into her office. It was the first time he'd been inside it. There was a window, a plant that needed water, and a whiteboard covered in someone else's handwriting.

"Last week, you and Ravi's team reviewed the supplier accounts," she said. "I want it in the Q2 report as a finding. **Q2-F02.** It's the most important thing in the report, and it's the one the board will argue about, because the solution means more work for the people who manage suppliers." She paused. "So it has to be **right**. Every number. Every word. Nothing bigger than the evidence, and nothing smaller. Can you do that by Wednesday?"

"Yes," said Bilal.

"Then write it." She turned back to her screen, and then turned round again. "And Bilal. Calderbrook's tester. You made him change his finding without making him an enemy. Do the same for Ravi. Half of this finding is about his team's process."

Back at his desk, Bilal opened the notes from the review. Two pages. Twenty-three accounts. Nine without an end date. Four without MFA. Six that nobody had used for more than ninety days, including two for suppliers whose contracts had **ended**. And at the top, the incident from May: `vendor-remote01`, no MFA, no end date, used from an unknown address at midnight.

He wanted to write *Supplier accounts are a critical security failure*. He could feel the sentence in his fingers.

He didn't. He wrote the **evidence** first, the way he'd decided after Calderbrook. Then the impact. Then he went to see Ravi.

Ravi read the draft standing at his own desk. Bilal waited for him to get defensive, the way Dan had on Thursday.

He didn't.

"*The process does not require an end date,*" Ravi read aloud. "Not *Ravi's team didn't add end dates*." He looked up. "Thank you."

"It's true," said Bilal. "There's no policy. Your team created every account exactly as it was asked to, by email. The problem is that nobody asked for an end date. Not that your team forgot one."

Ravi nodded slowly. "Can I add something? It's not in your notes." He pointed at the screen. "Two of these accounts have logins from **two different cities** on the same day. Manchester and Leeds, an hour apart. I think the supplier is sharing one account between several of their staff. I haven't checked it properly."

"Then I'll write it as **not confirmed**," said Bilal. "*Appears to be shared; not yet confirmed.* And add it to the recommendation: *confirm with the supplier.*"

Ravi looked at him for a moment. "Marta trained you," he said.

"Marta, and a man called Dan, and a tester called Tom."

> **Big question for you:** Priya said this finding must be *nothing bigger than the evidence, and nothing smaller*. Bilal felt tempted to write *critical security failure*, and Ravi was relieved to read *the process does not require an end date*. Why does the **wording** of a finding matter so much to the people whose work it describes? Can a finding be completely honest **and** kind?

---

## How to work today

1. **Evidence first, title last** (Day 2, Skill tip).
2. **Two readers:** the first sentence of the impact and the title for the board; the detail for Ravi's team.
3. **Observed / inferred / not confirmed:** every sentence must show which it is.
4. **About the process, not the people.**
5. **Recommendations:** short term + long term, specific, with owners and dates.

---

## Task 1: Study a model finding (15 minutes)

This is a finding from Northstar's Q1 report, written by Marta. Read it twice. Highlight observed facts in one colour and inferred risk in another.

> **Q1-F04: The admin interface of file server FS-02 can be reached from the guest Wi-Fi network**
>
> **Severity:** Medium *(Northstar risk scale. Impact: significant. Likelihood: unlikely, because a valid admin password is still required.)*
> **Status:** Fixed (19 March 2026)
> **Affected asset:** FS-02 (HR file server), web admin interface on port 8443
>
> **Description**
> The guest Wi-Fi network, which is used by visitors and contractors, is meant to give access to the internet only. During a routine scan on 9 March, we found that devices on the guest network could also reach the web admin interface of FS-02. A firewall rule that should block this traffic was missing. It appears to have been removed during a network change in January, but the change record does not say why.
>
> **Impact**
> A visitor on the guest Wi-Fi could reach the FS-02 login page. If they also had, or could guess, a valid admin password, they could read or change HR files, including salary and sickness records. This would be a serious personal data breach.
> We found no evidence that the interface was accessed from the guest network: the FS-02 logs for 1 January to 9 March show no connections from guest addresses.
>
> **Evidence**
> 1. Connected a test laptop to the guest Wi-Fi (address 10.50.0.23).
> 2. Opened `https://fs-02.northstar.internal:8443`.
> 3. The FS-02 login page loaded (screenshot 1).
> We did not attempt to log in.
>
> **Recommendation**
> - **Short term (completed 19 March):** the network team restored the firewall rule. Re-tested: the page no longer loads from the guest network.
> - **Long term:** the network team should add a monthly automated test that checks the guest network cannot reach any internal system, and should record the reason for every firewall change.

### Questions

1. Find the **verdict** of the finding. Where is it?
2. Why is the severity **Medium** and not High? Quote the words that explain it.
3. Find **two** phrases that show something was **not confirmed** or **not done**.
4. Find the sentence that **limits** the impact. Why is it important for the board?
5. *A firewall rule that should block this traffic was missing.* Who removed it? Why doesn't the finding say? Is this honest passive or evasive passive (Week 11)?
6. Is the long-term recommendation addressed to the **symptom** or the **cause**? Explain.

---

## Task 2: Repair a bad finding (15 minutes)

A new analyst wrote this finding for an internal review. Marta returned it with one comment: *Everything in this is probably true, and none of it is usable.*

> **Finding 3: MASSIVE PASSWORD PROBLEM!!!**
> **Severity:** Critical
>
> The IT team failed to configure the HR system properly and as a result it is extremely vulnerable. Passwords are trivially easy to guess and hackers can easily get into every account. This is a complete disaster waiting to happen. The minimum password length is 6 characters and there is no lockout. We checked the settings on 24 June.
>
> **Recommendation:** Improve password security ASAP and follow best practice.

1. Find **at least ten** problems. Use these headings: *title / severity / blame / exaggeration / observed vs inferred / missing information / recommendation / tone.*
2. Which **two** sentences are **observed** facts? Which sentences are opinions?
3. What do you still need to know before you can rate the severity? Write **four** questions. (Think: MFA? who can reach the system? how many accounts? any evidence of attack?)
4. Rewrite the **title** and the **recommendation** only. Give the recommendation two levels.

---

## Task 3: Plan Q2-F02 (15 minutes)

These are the notes from the supplier account review. Read them carefully.

> **Supplier account review, 22–26 June 2026 (Bilal Khan, SOC; Owen Price, Infrastructure)**
> - Source: export of all accounts in the "Suppliers" group in the directory, 22 June. **23 accounts**, for **11 suppliers**.
> - All 23 can use the **VPN**. **7** also have access to file shares (FS-01, FS-03).
> - **9** accounts have **no expiry date**. Others: expiry set by the requester; between 1 and 24 months.
> - **4** accounts have **no MFA** (3 of these are among the 9 with no expiry).
> - **6** accounts not used for **90+ days**, but still enabled. 2 of these belong to suppliers whose contracts have **ended** (Quayside Catering, ended Jan 2026; Talbot Lifts, ended Mar 2026).
> - Checked VPN and directory logs for 1 April–25 June for the 6 inactive accounts: **no logins**.
> - **2** accounts (both for one supplier, Harbourline Facilities): logins from Manchester and Leeds within an hour, same day, several times. Ravi thinks they're **shared** by several supplier staff. **Not confirmed** yet. *(Added by Ravi, 29 June.)*
> - **No written policy** for supplier accounts. Accounts created by Infrastructure on request by email from any Northstar manager. Request form doesn't ask for end date or owner.
> - **Incident, 7 May:** `vendor-remote01` (no MFA, no end date) used from an unknown address (198.51.100.23) 23:50–00:31. Disabled 08:47. No data taken (see incident report IR-2026-014).
> - Industry: Helmsby's 2026 survey: an account without MFA was involved in 31 of 52 incidents its customers reported in 2025 (Helmsby, 2026).

1. **Sort** every fact into three columns:

| Observed (confirmed) | Inferred risk (could / may) | Not confirmed / not tested |
|---|---|---|
| | | |

2. **The "so what" chain.** Start with *9 accounts have no expiry date* and build a chain to a business consequence. Stop at the last link that's **true**.
3. **Severity.** Using the Northstar scale (*likelihood: rare, unlikely, possible, likely, almost certain; impact: minor, moderate, significant, major, severe*), choose a likelihood and an impact. Write **one sentence** for each that gives the reason. Then choose a severity: Medium, High or Critical.
4. **Cause.** Is the cause *the Infrastructure team made mistakes* or *the process doesn't ask for an end date, an owner or MFA*? Write the cause in one sentence, about the process.
5. **Title.** Write three possible titles. Check each against the evidence: is any word bigger than what you found? Choose the best.

---

## Task 4: Write it (30 minutes)

Write **Q2-F02** in full. Rules:

- **250 to 350 words** (not counting the title, the severity line, the status line and the asset line).
- **Headings:** title · severity (with basis) · status · affected assets · description · impact · evidence · recommendation · references.
- **Description:** what's wrong, and the **cause** (the process).
- **Impact:** first sentence for the **board** (business terms); then the detail. Include **one limiting sentence** (what you **didn't** find).
- **Evidence:** what was reviewed, when, by whom, and the key numbers. Mention the shared accounts as **not confirmed**.
- **Recommendation:** **short term** (with owners and a date) and **long term** (a policy: owner, end date, MFA, regular review). Use *should* or *we recommend*.
- **References:** the incident report and the Helmsby survey (Harvard citation in the text, Week 15).
- **No** blame, no *critical failure*, no *all*, no *trivially*.

**Check before handing it in:**
- [ ] Every number matches the notes. (23, 11, 7, 9, 4, 6, 2, 2.)
- [ ] The title contains no word bigger than the evidence.
- [ ] Each sentence is clearly observed, inferred or not confirmed.
- [ ] The cause is the **process**, not people.
- [ ] Severity has a basis.
- [ ] The recommendation has owners and dates, and fixes the cause.
- [ ] Ravi could read it without feeling attacked. Priya could read the first sentence of the impact and understand the risk.

**Then:** compare your finding with the example in [Answers.md](Answers.md). Write **one** thing yours does better and **one** thing the example does better.

---

## Task 5: Present it (10 minutes)

On Wednesday, Priya walks the board through the report. She asks you to brief her first, at her desk, in **45 seconds**.

1. **Prepare** a 45-second spoken summary of Q2-F02: the verdict first, then the main evidence, the risk, and what you recommend.
2. **Record** it. Under 45 seconds?
3. **Practise two answers** (one or two sentences each):
   - Priya, as a director: *"Has anyone actually got in through one of these accounts?"*
   - Priya, as the Operations Director, who manages the suppliers: *"This is going to create a lot of work for my managers. Is it really necessary?"*
4. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 17, Q2-F02 briefing to Priya, 45 seconds, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Analysis** (Tasks 1 and 2) | many wrong | most answered; some problems found | Task 1 well answered; 10+ problems and 4 good questions in Task 2 |
| **Planning** (Task 3) | columns mixed up | mostly right; severity without reasons | correct columns; true chain; severity with reasons; cause about the process |
| **Accuracy and precision** (Task 4) | a number wrong, or the title bigger than the evidence | accurate, but one sentence unclear (observed or inferred?) | every number right; every sentence clearly observed, inferred or not confirmed; limiting sentence included |
| **Structure and recommendations** (Task 4) | parts missing; vague recommendation | all parts; recommendation not prioritised or without owners | all parts; impact for both readers; short and long term, owners, dates, aimed at the cause |
| **Speaking** (Task 5) | did not record | recorded once, or over 45 seconds | recorded twice, under 45 seconds, verdict first, both answers practised |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Analysed Marta's model finding (Task 1).
- [ ] Found 10+ problems in the bad finding, and rewrote its title and recommendation (Task 2).
- [ ] Planned Q2-F02: columns, chain, severity, cause, title (Task 3).
- [ ] Wrote Q2-F02 in full, and checked it (Task 4).
- [ ] Recorded the 45-second briefing twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**Show it to the person it describes, before it's published.** Bilal showed his draft to Ravi before it went to Priya. It's a habit worth keeping. The person whose system, process or code is described will often spot a factual error you missed (Ravi added the shared accounts), and they'll trust the final report far more if they've seen it first. It doesn't mean they can change your conclusions. It means there'll be no surprises in the board meeting.

## Study tip

**Keep a "verbs of evidence" list.** On one page of your phrase bank, write three columns: *observed* (*confirmed, retrieved, was able to, returned, showed*), *inferred* (*could, may, would allow, is likely to*), and *not confirmed* (*appears to, was not tested, could not be confirmed, is suspected*). Every time you read a good report, add one new verb. Before you hand in any finding, check every verb against the list.

---

## Connections: how today links to everything else

- **Week 11:** honest passive (*a firewall rule... was missing*) and cause, condition, effect, fix.
- **Week 13:** writing about a colleague's mistake without blame: *used by someone else*, not *hacked*.
- **Week 14:** evidence, steps, and *what I did and didn't do*.
- **Week 15:** citing a source in a work document (Helmsby, 2026).
- **Days 1 and 2:** two readers, severity with a basis, observed vs inferred, recommendations in two levels.
- **Week 19:** meetings: disagreeing politely when the Operations Director says *Is it really necessary?*
- **Week 24:** the capstone incident report.

## End of English, Chapter 83

Bilal sent Q2-F02 to Priya on Tuesday afternoon, a day early. 312 words. Every number checked three times.

The title said: ***Supplier accounts are created without end dates, owners or a requirement for MFA***.

Priya read it at her desk, then printed it, which she never did, and read it again with a pen. She didn't change anything. She added one line at the top, in her own handwriting, and gave it back to him:

> ***This is the finding the board will remember. Thank you. P.***

Ravi came to the SOC at five, with a printout of the same finding. He'd highlighted one sentence in yellow: *The current process does not ask the requester for an end date, an owner or MFA; every account was created exactly as requested.*

"I'm going to write the new policy," he said. "Before the board meets. So when they read your recommendation, they can see it's already started." He paused. "Will you read it? The policy. Before I send it."

"Of course."

"Plain English," said Ravi. "Graham test. I know."

---

## A word for you before you sleep

Today you wrote a complete finding: the unit that every security report is built from, and the thing your work will be judged on for the rest of your career. Accurate numbers, a title the evidence can carry, verbs that show what you know and what you suspect, a cause in the process and not in a person, and recommendations that someone can act on. Ravi chose to write a policy because of how the finding was written. That's what good professional English does: it doesn't just describe problems; it makes people want to fix them.

---

## Notes (hard words explained)

- **Expiry date:** the date when something (an account, a password, a contract) stops being valid.
- **Directory:** (here) the central system that stores user accounts and groups, such as Active Directory or Entra ID.
- **Shared account:** one account used by several people. It makes it impossible to know who did what.
- **Change record:** a written record of a change to a system: what, when, who, and why.
- **Lockout:** a setting that blocks an account for a time after several wrong passwords.
- **Operations Director:** the senior manager responsible for how the company runs day to day, often including suppliers and facilities.
