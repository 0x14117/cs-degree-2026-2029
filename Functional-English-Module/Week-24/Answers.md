# English Week 24: Answers (with reasons)

**Read each section only after you've finished that day's work, and stopped the timer.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the week it comes from and read that week's Day 5 table again. For writing and speaking, the models show **one** good way. Your answer is right if it's **accurate**, **clear for the reader**, **calibrated** (certainty matches evidence), **blameless**, and correct.

> Northstar Systems, Harbourline Facilities, Halden Logistics, Kestrel Software, PayLine Services, and all people, products, figures and IP addresses (from the ranges reserved for documentation) are **fictional**, created for this course.

---

## Contents

1. [Day 1: Quick-fire answers](#day-1-quick-fire-answers)
2. [Day 2: Capstone models](#day-2-capstone-models)
3. [Day 3: Practice final](#day-3-practice-final)
4. [Day 4: Final exam](#day-4-final-exam)

---

## Day 1: Quick-fire answers

### Part 1: Foundations

**1.** *My name is Bilal. I'm from Mardan, and I'm interested in cyber security.* (No *Myself...*; *belong* isn't used for where you're from; *have* an interest, not *am having*.) **Week 1, Week 3**

**2.** *Kev blocked the IP on the firewall at 14:20.* (S → V → O → place → time.) **Week 2**

**3.** *Why did the backup fail?* / *Do you know why the backup failed?* (Indirect: statement order, no *did*.) **Week 2**

**4.** *runs* (routine); *is scanning* (now). **Week 3**

**5.** *I was reading the logs when the alert appeared.* **Week 4**

**6.** (a) *have blocked* (result now) (b) *blocked* (finished time: *at 14:05*). **Week 5**

**7.** (a) *since* (a start) (b) *for* (a length). **Week 5**

**8.** (a) *mustn't* (forbidden) (b) *don't have to* (not necessary). **Week 6**

**9.** *an* IP address, *a* URL, *an* hour, *a* user, *an* MFA prompt. (By **sound**: *an eye-pee*, *a you-are-ell*, *an em-eff-ay*.) **Week 7**

**10.** *We received a lot of information and some advice about the malware.* (All three are uncountable.) **Week 7**

### Part 2: Working English

**11.** **No.** *Prior to 4.2.1* means *before* 4.2.1, so 4.2.1 is **not** affected. With *through 4.2.1*, version 4.2.1 **is** affected. **Week 9**

**12.** *Although the alert was noisy, it was real.* (No *but*.) **Week 10**

**13.** **No commas.** There are three servers, and the clause tells you **which one**: it's defining. **Week 10**

**14.** *The network team configured the firewall incorrectly.* (Active, with the owner. In a **review**, you'd write *the network team* as a role, and add *why it made sense at the time*: Week 22.) **Week 11**

**15.** *If we **had patched** in March, the attacker **couldn't have got** in.* (Never *would* after *if*; third conditional.) **Week 11, Week 22**

**16.** *We're investigating why the backup failed.* (Hidden verb → real verb; active; shorter.) **Week 12**

**17.** *FS-03 logs: read access needed by Friday* (topic + what you need + when). **Week 13**

**18.** *Can I make it happen? What should happen? What happens instead? How bad is it?* **Week 14**

**19.** **Do:** stop; write down what you saw and did; report it **privately** to the company (look for `/.well-known/security.txt` or a security contact). **Don't:** explore further, download the data, or share it publicly. **Week 14**

**20.** A **paraphrase** uses your own words **and** your own sentence structure; **patchwriting** keeps the original sentence and only swaps some words for synonyms. **Week 15**

### Part 3: Professional English

**21.** **The executive** (*Are we safe? What's the biggest risk? What will it cost? What do you need from me?*) and **the engineer** (*What exactly? Where? How do I fix it?*). **Week 17**

**22.** *Because the supplier account was shared by three engineers and had no MFA, there is a risk that an attacker could log in with a stolen password, which could lead to ransomware across every Leeds file share.* **Week 17**

**23.** *This **suggests** that MFA **prevents most** password-based attacks.* (No *proves*; no *all*.) **Week 18**

**24.** **Yesterday** (what I did), **today** (what I'll do), **blockers** (what's stopping me). **Week 19**

**25.** *I can see why it looks like a false positive, but I think it's real: the same IP has appeared in two other alerts today. Could we treat it as real until we've checked?* (Acknowledge → view → evidence → suggestion.) **Week 19**

**26.** *A firewall is a bit like a security guard at the entrance to a building: it checks everyone coming in and out, and only lets through what's on the list. The difference is that it checks thousands of connections a second, and it can't stop someone who already has a valid pass.* **Week 20**

**27.** **S**ituation, **T**ask, **A**ction, **R**esult. *I found the cause in the logs, rolled back the faulty update and tested the service; it was working again within 40 minutes.* (**I**, specific steps, a number.) **Week 21**

**28.** *Kev said that he had disabled the account and that he would check the logs the next day* (or: *on Tuesday 17 November*, with the real date). **Week 22**

**29.** ***may have*** (we can see the traffic, but not its content). **Week 22**

**30.** *Could you [say exactly what] and reply by Wednesday, please?* For example: *Could you approve the request and reply by Wednesday, please?* **Week 23**

---

## Day 2: Capstone models

There's no single right report. Use these to compare **shape, tone and certainty**, not to copy.

### Model executive summary (about 190 words)

> ***1. Executive summary: Leeds ransomware contained and restored; two decisions needed***
>
> On Friday 16 October, ransomware encrypted the files on our Leeds file server. No ransom was paid. We restored the files from the previous night's backup, and Leeds staff were working normally by 09:00 on Monday 19 October. About one working day of changes was lost.
>
> The attacker got in at 02:14 on Thursday 15 October through a supplier account that was shared by three engineers and had no MFA, because a temporary exception had never ended. About 2.1 GB of data may have been copied from the Finance and Projects shares; a forensic review will confirm what it contained by 27 November. We reported the incident to the ICO as a precaution on 19 October.
>
> Four of our five actions are complete. Every exception and alert exclusion now has an owner and an end date, each supplier engineer has an individual account with MFA, and supplier access is limited to what it needs. The total cost so far is about £28,100.
>
> We ask the board for two decisions: to require security standards in every supplier contract, and to approve about £15,000, plus £4,000 a year, for an offline copy of our critical backups.

### Model section 4: Why it happened (about 170 words)

> ***4. Why it happened: three temporary decisions with no end date***
>
> Three decisions, each reasonable at the time, combined to make the attack possible.
>
> First, in July the infrastructure manager approved a 30-day MFA exception for the shared supplier account, as the process allowed, because the supplier needed time to set up individual accounts. The end date was recorded only in the ticket; the process had no end-date field and no reminder. Had it included one, MFA would have been required again from 8 August, and the login at 02:14 would have needed a second factor.
>
> Second, a SOC analyst excluded supplier accounts from the unusual-location alert, because they were causing false alerts almost every day. This reduced the noise, but it also meant that the attacker's login was not flagged.
>
> Third, the supplier account could reach every Leeds file share, not only the one it needed. If its access had been limited, the ransomware could not have reached most of the files.
>
> None of these was one person's mistake. Each was meant to be temporary, and nothing made it end.

### Model section 6: Why we did not pay (about 100 words)

> ***6. Why we did not pay the ransom***
>
> We did not pay, in line with our policy, for three reasons. First, paying does not guarantee that the files are returned, or that copied data is not published anyway. Second, paying marks an organisation as one that pays, which makes a future attack more likely. Third, in some cases, paying could break UK sanctions law, depending on who the attackers are.
>
> Most importantly, we did not need to. Our backups had been restore-tested in September, and the restore was completed and checked within 54 hours of the attack. Paying might have been quicker; it would not have been safer.

### Model section 9: Decisions for the board (about 150 words)

> ***9. Decisions for the board***
>
> **Decision (a): supplier security requirements.** We recommend that every supplier contract require individual accounts, MFA, and notification of any security compromise within 24 hours, from each contract's next renewal, and for all new contracts from 1 January 2027. **Cost:** no direct cost. **Benefit:** suppliers will be contractually responsible for the controls that failed in this incident. **Risk if not approved:** another supplier could share an account, or fail to tell us about a compromise, as happened in September.
>
> **Decision (b): an offline copy of critical backups.** We recommend approving about £15,000 (one-off) and about £4,000 a year for a second copy of critical backups that an attacker on our network cannot change or delete. **Benefit:** in this incident the attacker did not reach our backups; this makes sure that, next time, they cannot. **Risk if not approved:** a future attack could encrypt both our data and our only backup.

### Model briefing: opening and close (word for word)

**Opening (about 45 seconds):**

> *Good morning. On the sixteenth of October, ransomware encrypted the files on our Leeds file server. Today, Leeds is working normally, no ransom was paid, and four of our five actions are complete. I'm going to ask you for two decisions: supplier security requirements in every contract, and an offline copy of our critical backups.*
>
> *I'll cover four things: how the attacker got in, what it cost us, why it happened, and then the two decisions, which I'd like to spend most of our time on.*

**Close (about 30 seconds):**

> *To sum up: the attack is contained, Leeds is back to normal, and we've fixed the conditions that made it possible. We'll know what was in the 2.1 gigabytes by Friday. Today, I'm asking you to approve supplier security requirements in every contract, and fifteen thousand pounds for an offline copy of our backups, so that next time, one copy is never our only copy.*
>
> *That's everything from me. I've asked for two decisions today. Before I take your questions: is there anything else you think we should know?*

### Model answers to the eight board questions

1. **Why didn't we pay?** *No, and I think it was the right decision. Paying doesn't guarantee we get our files back, or that copied data isn't published anyway, and it marks us as a company that pays. And we didn't need to: our backups were tested in September, and we restored everything except Friday's work in about two days. Paying might have been quicker. It wouldn't have been safer.*
2. **Whose fault was it?** *It wasn't one person's fault. Three reasonable decisions in July were all meant to be temporary, and our processes had no way to make them end. That's what we've fixed: every exception and every alert exclusion now has an end date.*
3. **How sure are we that no customer data was taken?** *We have no evidence that customer data was affected, but I can't yet say it wasn't. About 2.1 gigabytes was copied out of the Finance and Projects shares, and we don't yet know what it contained. The forensic review will tell us by Friday, and I'll update the board the same day.*
4. **Couldn't this happen again tomorrow?** *No organisation can remove all risk. But this route is now closed: suppliers have individual accounts with MFA, their access is limited, and the alert that was switched off is back on. The two decisions today close the next two gaps.*
5. **What did this cost us?** *About twenty-eight thousand pounds so far: about eighteen and a half thousand in overtime and external support, and about nine and a half thousand in lost working time. That doesn't include the forensic review's final invoice; I'll confirm that by the end of next week.*
6. **Why £15,000, if the backups worked?** *Because this time, the attacker didn't reach them. At the moment we have one copy that an attacker on our network could reach. An offline copy means that, even in the worst case, we can always restore. One copy is no copies.*
7. **Why eight minutes from the call to the alert?** *The alert is designed to fire when a large number of files change, and it needs a few minutes of activity to be sure it isn't a normal backup or a big file move. The office manager noticed first, and her call was the right thing to do. We're looking at whether we can make the alert faster without creating false alarms, and I'll report back by the end of December.*
8. **A question you don't understand:** *Sorry, could you say that again?* / *Just to check: are you asking whether the attacker could still be in our network?* (Then answer that question, first.)

---

## Day 3: Practice final

### Section A (1 mark each)

**1. (c)** A subject question (*who* is the subject): no *did*. **Week 2**
**2. (a)** *since January*: present perfect. **Week 5**
**3. (d)** *when* + present for the future. **Week 6**
**4. (b)** *through 3.9.1* includes 3.9.1, so 3.9.1 and 3.9.0 are affected; 3.9.2 is the fix. **Week 9**
**5. (a)** *however* between two sentences: semicolon before, comma after. **Week 10**
**6. (c)** It says what is known and honestly says what isn't. (a), (b) and (d) hide **who** when the writer probably knows. **Week 11**
**7. (b)** Topic + need + when. **Week 13**
**8. (d)** *tomorrow*, said on Friday, means **Saturday**; written on Monday, use the date or the day. **Week 22**
**9. (a)** The evidence shows access, not copying: *may have*. **Weeks 18 and 22**
**10. (c)** *make a decision*; *roll it back* (pronoun in the middle). **Week 23**

### Section B (2 marks each)

**11.** ***The** attacker **had had** (or **has had**) access to **the** server **for** two days.* (½ each: *the*, *had had / has had*, *the*, *for*.) **Weeks 5 and 7**

**12.** (a) *Could you tell me where the logs **are**?* (b) *Do you know **whether / if** the backup **ran**?* **Week 2**

**13.** (a) *Harbourline, **which** is a facilities supplier, had one shared account for three engineers.* (Commas: there's only one Harbourline.) (b) *We moved one copy of the backups offline **so that** an attacker can't delete it.* **Week 10**

**14.** (a) *If the alert rule **hadn't excluded** supplier accounts, the 02:14 login **would have been flagged**.* (b) ***Had** the alert rule **not excluded** supplier accounts, the 02:14 login would have been flagged.* **Week 22**

**15.** *The infrastructure team is fixing the vulnerabilities and expects to finish by month end.* (14 words. *Expects to* keeps the meaning of *with a view to*: it's a plan, not a promise.) Accept any version with all the facts in 15 words or fewer. **Week 12**

**16.** (a) *The firewall rule was not updated after the change; the change process had no step to check it.* (No name, no *stupidly*; the condition, not the person.) (b) *About 300 MB of data **may have been** copied; its content is **not yet known**.* **Weeks 18 and 22**

**17.** (a) *Could you approve the request by 17:00 today, please?* (b) *This incident has had a serious impact, and we recommend reviewing the supplier's contract.* **Weeks 13 and 23**

**18.** Model: *I checked the reported emails, found twelve staff who had clicked the link, and reset their passwords within an hour. I also blocked the sender's domain and wrote a short warning for all staff. As a result, no accounts were compromised, and phishing reports went up by 40% the following month.* (1: **I** + at least two specific steps; 1: a number in the result.) **Week 21**

### Section C1 (1 mark each)

(a) Versions **7.2.0 to 7.4.1**, including both.
(b) **7.4.1 is affected** (*through* includes it); **7.1.9 is not** (it's before 7.2.0).
(c) A **valid account with the Operator role** (they must already be logged in as an Operator).
(d) Allow access to the administration interface only from **trusted IP addresses**, and **review** all Operator accounts; this **reduces** the risk but **doesn't remove** it.
(e) **No.** *Limited, targeted* means a small number of specific attacks; *widely exploited* would overstate what the source says (Week 15: keep the certainty).
(f) **Yes, Halden is affected** (7.3.8 is in the range), but the risk is **lower** than for an internet-facing server, because an attacker would need VPN access **and** an Operator account protected by MFA; Halden should still upgrade soon.

### Section C2: model (about 110 words, not counting the subject line)

> ***Subject:** FileBridge: Operator account misused overnight; contained, upgrade at 18:00*
>
> *An Operator account was used to read three FileBridge configuration files last night. The account is now disabled, and every credential in those files has been changed.*
>
> *At 23:40 on Tuesday 24 November, the account was used from an unknown IP address (198.51.100.77). Its password may have been obtained through a phishing email on Monday; we are still investigating this. We disabled the account at 00:15, and rotated all the credentials stored in the three files by 09:00 today.*
>
> *We will upgrade FileBridge to 7.4.2, which fixes the vulnerability, at 18:00 today. I'll send you the next update by 12:00 tomorrow, or sooner if we find anything new.*

**Marking (8):** **1** BLUF (what happened and that it's contained, first); **1** blameless (no *Jamie*, no *hacked by some hacker*, no *because he clicked*); **1** calibrated (*may have been obtained*; no *definitely stolen*; no *100% secure*, no *never again*); **1** precise times and numbers (23:40, 00:15, 09:00, three files, 18:00); **1** facts accurate (nothing invented; *read*, not *stolen*); **1** no translated forms (*kindly, do the needful, revert back, updation, on yesterday night*); **1** grammar and articles correct; **1** natural tone and length (100–140 words).

### Section C3: model email (about 160 words, not counting the subject line, greeting and sign-off)

> ***Subject:** Approval needed by 14:00: FileBridge offline 18:00–20:00 tonight for a security fix*
>
> *Dear Anne,*
>
> *I need your approval, by 14:00 today, to take FileBridge offline from 18:00 to 20:00 this evening, so that we can install an urgent security fix.*
>
> *Last night, someone used one of our FileBridge accounts, without permission, to read three configuration files. We closed the account within an hour, and we've changed every password that was in those files. We don't believe any invoices or customer data were affected, but we're still investigating.*
>
> *The fix closes the weakness that made this possible. I know it's month end, and that suppliers won't be able to upload invoices during those two hours. If we wait until the weekend, though, the system stays vulnerable for three more days. We have a temporary protection in place, but it reduces the risk; it doesn't remove it.*
>
> *Could you reply to let me know whether we can go ahead tonight? If it helps, I can ask suppliers to upload before 18:00 or after 20:00.*
>
> *Kind regards,*
> *[Your name]*

**Marking (10):** subject line and BLUF (2); what happened, plain, accurate, calibrated (2); the choice and the risk of waiting, in business terms (2); what you need, clearly (1); tone (1); language (1); length (1).

### Section D: model answers

**D1 (about 60 seconds):** *Good morning. Last night, someone used one of our FileBridge accounts without permission and read three configuration files. We closed the account within forty minutes, and we've changed every password that was in those files. The system that was attacked has a known weakness, and we're fixing it at six o'clock this evening. That means two hours when suppliers can't upload invoices, and I need Finance to agree to that by two o'clock. I'll update you all again tomorrow at midday.*

**D2:** *Not as far as we know. The files that were read contained system passwords, not customer data, and we've changed all of those passwords. We're still checking the logs, and I'll tell you by midday tomorrow if that changes.*

**D3:** *Because the weakness is being used by attackers right now, and our system is one of the ones affected. We have a temporary protection in place, but it only reduces the risk. Waiting three days means three more days of risk; fixing it tonight costs us two hours.*

**D4:** ***No, it wasn't Jamie's fault.*** *Phishing emails are designed to look real, and good people click them every day. What made it possible was an account that could read every configuration file, and a system that was one version behind. We're fixing both.* (Answer **first**. Don't argue about Jamie; move to the **what**.)

**D5:** *It means changing passwords and keys so the old ones stop working. It's a bit like changing the locks after someone has copied your key: even if they still have the old key, it won't open anything.*

---

## Day 4: Final exam

### Section A (1 mark each)

**1. (d)** *One of* + plural noun + **singular** verb. (a) *malware* is uncountable: *is*; (b) the head noun is *list*: *is*; (c) *every* + singular: *user has*. **Week 7**
**2. (b)** Finished time (*at 14:05*) → past simple; *since then* → present perfect. **Week 5**
**3. (a)** *mustn't* = forbidden. **Week 6**
**4. (c)** Only one CEO: non-defining; commas on **both** sides. **Week 10**
**5. (b)** *unless* = *if not*. **Week 11**
**6. (d)** A topic sentence makes a **point** (a controlling idea), not an announcement. **Week 12**
**7. (a)** *asked whether* + statement order + backshift. **Week 22**
**8. (c)** Strong evidence → *must have*. **Week 22**
**9. (b)** Natural, correct, formal enough. (a) *entered in, by means of* is translated; (c) *did an entry* isn't a collocation. **Week 23**
**10. (a)** Answers the question, honestly, with the **what**, and the fix. **Weeks 22 and 24**

### Section B (2 marks each)

**11.** *I **know** that **the data** was deleted from **the** server **yesterday**.* (½ each: *know* (stative), *data* (uncountable, no *-s*), *the server*, no *in* before *yesterday*.) (*the data* or *data* both accepted.) **Weeks 3, 4 and 7**

**12.** (a) *Why did the backup fail?* (b) *Who changed the firewall rule?* (Subject question: no *did*.) **Week 2**

**13.** (a) *We have patched 371 of the 412 laptops so far.* (b) *We haven't patched the other 41 yet; we expect to finish them by Friday 4 December.* (1 each: present perfect correct, with *so far* / *yet* in the right place; any sensible date.) **Week 5**

**14.** (a) *If we **don't update** our supplier contracts, a supplier **may / could / will** share an account again.* (b) *If the backups **hadn't been tested** in September, Leeds **wouldn't be working** normally today.* (Past condition → present result.) **Weeks 11 and 22**

**15.** *The security team has decided that suppliers must stop sharing accounts now.* (12 words.) Also good: *The security team has decided: suppliers must stop using shared accounts immediately.* (1: active, with the security team as subject; 1: all facts kept, 12 words or fewer.) **Weeks 11 and 12**

**16.** (a) *Helen Marsh said that she **wasn't** convinced that the backups **needed** more money.* (b) *The CEO **told Bilal to send** the final forensic report **the following week**.* (or *the week after the meeting*; or the dates). **Week 22**

**17.** (a) *We're looking **into it**.* (b) *The breach **caused** serious damage.* (c) *Please **log in** with your new password.* (d) *It is **highly** likely that the email was fake.* (½ each.) **Week 23**

**18.** (a) *The attacker was in our network for about 37 hours, from 02:14 on Thursday 15 October until the help desk was told at 15:03 on Friday 16 October.* (b) *Could you review my report by Friday, please?* or *When you have a moment this week, could you look at my report? I'd value your comments.* **Weeks 13 and 23**

### Section C1 (1 mark each)

(a) **Between 2 and 9 November 2026.**
(b) **Employees' names, employee ID numbers, bank sort codes and the last four digits of bank account numbers.**
(c) **No.** The letter only says that PayLine has **no evidence** that full account numbers were accessed, which isn't the same as saying they weren't. Write: *PayLine says it has no evidence that full bank account numbers were accessed.* (Week 15: keep the certainty, and attribute it.)
(d) **Customers who had moved to Portal v3 before 2 November.**
(e) PayLine will **contact each affected customer individually by 30 November** to confirm whether their data was involved. (It has also reported the incident to the ICO.)
(f) **Yes, Northstar may have been affected**, because it was still using Portal v2 for the whole period of the access (2 to 9 November); PayLine will confirm by 30 November. (Not *we were affected*: that isn't confirmed. Not *we weren't*: we were on v2.)

### Section C2: model (about 115 words, not counting the subject line, greeting and sign-off)

> ***Subject:** PayLine incident: Northstar may be affected; staff warning recommended today*
>
> *Hi Priya,*
>
> *Northstar may have been affected by a security incident at PayLine, our payroll provider. PayLine will confirm by 30 November.*
>
> *PayLine says that between 2 and 9 November, someone accessed a server used by its older reporting portal. We used that portal until 12 November. The reports that may have been accessed contain staff names, employee IDs, sort codes and the last four digits of bank account numbers. PayLine says it has no evidence that full account numbers were accessed.*
>
> *I've asked PayLine to confirm whether our data was involved. In the meantime, I recommend that we warn all staff today about fake payroll and bank-detail emails. Could you approve the warning by 15:00?*
>
> *Thanks,*
> *[Your name]*

**Marking (8):** **1** BLUF (*may have been affected*, first); **1** blameless (no *HR team should have*); **1** calibrated (*may*, *no evidence*; not *confirmed*, not *all bank details leaked*); **1** precise (dates: 2–9 Nov, 12 Nov, 30 Nov; the exact data fields); **1** accurate (nothing invented, nothing missing); **1** no translated forms (*Respected Madam, kindly, revert back, informations, do the needful*); **1** grammar (articles, *we have used ... since* / *we used ... until*, *all our employees'*); **1** a clear next step and request; natural tone; 100–140 words.

### Section C3: model executive summary (about 210 words)

> ***PayLine payroll incident: our staff data may be affected; one decision needed by 4 December***
>
> PayLine, our payroll provider, has told us that someone accessed one of its servers between 2 and 9 November. We were using the affected part of PayLine's service at that time, so the personal data of our 240 staff may have been involved. PayLine will confirm by 30 November.
>
> The information that may have been accessed is staff names, employee ID numbers, bank sort codes and the last four digits of bank account numbers. PayLine says it has no evidence that full bank account numbers or passwords were accessed.
>
> The main risk for Northstar is targeted phishing: convincing fake emails, using real names and employee IDs, that ask staff to "confirm" or change their bank details. If one succeeded, a salary payment could go to a criminal's account.
>
> We have already warned all staff, and HR and Finance will now confirm any change to bank details by phone, using a number they already hold.
>
> **Decision needed:** if PayLine confirms that our data was involved, we recommend offering all staff 12 months of identity protection, at a cost of about £3,600 (about £15 per person). It would help staff spot misuse of their details early, and show that we take their data seriously. We'd be grateful for your decision by Friday 4 December.

**Marking (10):** headline and BLUF (2); what happened and what's unknown, calibrated (2); the risk in business terms (1); what we've done (1); the decision: cost, condition, benefit, deadline (2); tone and language (1); length 160–220 (1).

### Section D: model answers

**D1 (about 60 seconds):** *Good morning. PayLine, our payroll provider, has told us that someone accessed one of its servers earlier this month. We were using that part of their service at the time, so our staff's names, employee IDs and some bank details may have been seen. We don't know yet; PayLine will confirm by the thirtieth. The main risk for us is fake emails asking staff to change their bank details. We've warned everyone today. I'll need one decision from you later, on identity protection for staff, and I'll bring the details on Friday.*

**D2:** *We don't know yet. We were using the affected part of PayLine's service during the attack, so we may have been, and PayLine will confirm by the thirtieth of November. Until then, we're acting as if we were.*

**D3:** *We have no evidence of that. The Leeds attack came through one of our suppliers' accounts; this one happened inside PayLine's own systems. I won't say it's impossible, but nothing we've seen links them.*

**D4:** ***Because it's our staff who carry the risk, not PayLine.*** *If someone uses their details, it's our people who'll get the fake emails and the worry. Fifteen pounds a person helps them spot problems early, and shows them we take it seriously. We'll also ask PayLine whether they'll cover the cost.*

**D5:** *Tell them to be careful with any email, call or text about their pay or bank details, even if it uses their real name and employee number. Nobody from HR or Finance will ever ask them to change bank details by email. If they're not sure, they should phone HR on the usual number, not reply.*

---

**Well done.** Whatever your marks, you've finished. Go to [Day 5](Day-5-Mark-Reflect-Celebrate.md).
