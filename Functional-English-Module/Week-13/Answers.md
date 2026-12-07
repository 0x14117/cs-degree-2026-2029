# English Week 13: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Most answers this week are your own writing: the examples here show **one** good way. If yours is different, check it against the reader: would **they** understand it, and could they act on it straight away?

---

## Contents

1. [Day 1: Revision questions](#day-1-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Revision questions

**1.** Examples: (a) *VPN: can't connect since this morning, need help before 14:00* (b) *Firewall review: can we meet on Wednesday 13 May?* (c) *Action needed: approve the MFA rollout by Friday* (d) *FS-03 logs: missing since Monday, can you check?*

**2.** (a) *Hi Kev, ... Thanks, Bilal* (or *Cheers*). (b) *Dear Dr Okafor, ... Kind regards, Bilal Khan*. (c) *Dear Sir or Madam,* or *Hello,* / *Dear [Company] Support Team, ... Kind regards*. (d) *Hi Priya, ... Thanks, Bilal* (normal with Priya), or *Dear Priya* if you want to be more formal for a serious topic.

**3.** *Hi Jess, could you send the phishing test summary to the training team? They're planning next month's sessions, and the results would help them choose what to focus on.*

**4.** *Could you send me the firewall configuration, please? I need it to check last night's alert. By the end of today, if possible.*

**5.** *Hi Ravi, just following up on my email below about log retention. Could we meet this week to talk about it? We had another alert on Monday that we couldn't investigate because the logs had been deleted. Thanks, Bilal*

**6.**
(a) *Could you reply as soon as you can, please?* (or *by [time], if possible*)
(b) *I have a question about the VPN.*
(c) *I've attached the report. Please let me know if you have any questions.*
(d) *Can we bring the meeting forward to this morning?*

**7.** *Hi Kev, FYI: Corvel has published an advisory (below), but we're not affected: it's only for version 11.x, and we run 10.x. No action needed. Thanks, B*

---

## Day 2: Revision questions

**1.** (a) **email** (approval needs a record) (b) **call** (urgent, happening now) (c) **chat** (d) **call** (too many messages; talk instead)

**2.** *Hi Jess, quick question: did you check the phishing report that Graham sent this morning? I'd like to know whether to close it or escalate it.*

**3.** Example:
> *@Marta Escalating: HR-LT-012 is sending a lot of data (900 MB so far) to an unknown IP. I can't confirm with the user whether it's legitimate. It's over the 500 MB rule. OK to isolate the laptop?*

**4.** *Hi Dan, I'm afraid I can't turn off EDR, even for an hour: it's what protects your laptop. If the build is slow, could you raise a request with the tool's name? Marta can look at an exception.*

**5.** *Sorry, my mistake: I sent the file to the wrong person. I've asked them to delete it, and they've confirmed they have.*

**6.** (a) *That's fine, thanks!* (b) *Any news on this?* (c) *I've already sent it: it's in your inbox from 10:15.* (d) *Thanks, got it.*

**7.** Example:
> *17:30 Update #2*
> *Status: resolved*
> *What we know: no other laptops connected to 203.0.113.88. The user copied the command from a website to install a font. Nothing was downloaded: the EDR blocked the file.*
> *What we're doing: IT will re-image MKT-LT-007 tomorrow morning (IT). Marta has spoken to the user.*
> *Next update: when the laptop has been re-imaged. Then we'll close the incident.*

---

## Day 3: Workshop

### Task 1: Marta's model pair

**(a)** The Teams message has things for **speed**: *@Priya*, *Escalating now*, *Can you call me?*, and the one decision she needs right now (telling the Finance director). The email has things for the **record** and for **decisions**: exact times, a list of confirmed facts, what isn't known yet, a recommendation about payments, CC to the people involved, and the next update time. Chat gets attention; email keeps the record.

**(b)** **Topic** (*suspected takeover of a Finance account*) + **status** (*account disabled*) + **what's needed** (*decision needed on payments today*).

**(c)** *As discussed by phone, we suspect that someone else has taken over the account of a Finance team member. We've disabled the account, and I need a decision from you about today's payments.* It tells Priya **what's happened (and what we've done)** and **what she must do**.

**(d)** So that Priya never mistakes a guess for a fact, and so that she can see exactly where the investigation stands. It also makes the next update easy: things move from *don't know* to *know*.

**(e)** *Should Finance hold all outgoing payments until Jess has finished checking (about 16:00)?* It's a **yes/no** question, with a time, and Marta gives her **recommendation** and the reason (*the account had payment rights*). Priya can answer with one word.

**(f)** *I'll send an update by 16:30, or sooner if we find anything.* She promises the **update**, not the answer (Week 6). *Or sooner* means Priya won't wait if something important happens.

**(g)** *Hacked* is a conclusion (and can sound like blame). *We suspect that someone else has taken over the account* is honest about what isn't proved yet, and it doesn't blame the user, who is also a victim.

### Task 2: Fixing the bad escalations

**(a) The Teams message.** Problems: (1) naked *Hi*; (2) five messages instead of one; (3) vague (*something weird*); (4) a guess as a panic (*we got hacked maybe??*); (5) no facts (which account, when, what IP); (6) no clear request (*check* what?); (7) *Pls* and *ASAP*: too informal for an escalation.
Example rewrite:
> *@Marta Escalating: a supplier account logged in to the VPN at 02:10 from an unknown IP and stayed connected for 30 min. No MFA on the account, and I can't confirm it was the supplier. OK to disable it?*

**(b) The email.** Problems (any eight): subject *Issue* is vague (no topic, status or need); *Respected Sir*; *I hope this email finds you well* + *I am writing to inform you that* (throat-clearing); the important fact is hidden in a 77-word sentence (no BLUF); long words (*utilised, observed*); hidden verbs (*performing a review*); waste (*which is a task that is carried out on a monthly basis*); stacked hedges (*it is my belief that this may possibly indicate that the account could potentially*); jargon (*threat actor*); vague facts (which account? when? which IP? what did you do?); *Kindly do the needful at the earliest* (no clear request); no next update; no name in the closing.

### Task 4: Model answers

**(a) The Teams message (about 50 words)**

> *@Marta Escalating: `vendor-remote01` (supplier VPN account, no MFA) logged in last night 23:50 to 00:31 from 198.51.100.23, not the supplier's range. Can't reach the supplier until 09:00. Remote account I can't confirm in 15 min, so escalating. OK to disable it now?*

**(b) The email (about 170 words)**

> ***To:** Priya Shah; Ravi Patel*
> ***CC:** Marta Nowak*
> ***Subject:** Incident: supplier VPN account used from an unknown IP: account disabled, two decisions needed by 10:30*
>
> *Hi Priya, hi Ravi,*
>
> *We suspect that someone other than the supplier used the `vendor-remote01` VPN account last night. Marta approved disabling it, and I disabled it at 08:47.*
>
> ***What we know:***
> *- The account was created on 31 March for a one-day support job. It was still enabled, with no MFA.*
> *- It logged in from 23:50 to 00:31 from 198.51.100.23. The supplier's known addresses are in 203.0.113.0/24.*
>
> ***What we don't know yet:***
> *- who used it, and what it did on our network.*
>
> ***Decisions needed by 10:30:***
> *1. Ravi: could your team check which systems the account connected to?*
> *2. Priya: should we treat this as a security incident and tell the supplier formally?*
>
> *I'll send an update by 11:00, after the supplier's support line opens at 09:00.*
>
> *Thanks,*
> *Bilal*

(Notice: no blame. The account *was created*, *was still enabled*: facts about a process. No *Owen*, no *your team forgot*.)

### Task 5: A model call (about 30 seconds)

> *"Hi Ravi, it's Bilal from the SOC. Quick one: the supplier VPN account, vendor-remote01, logged in last night from an address that isn't the supplier's. It has no MFA. Marta's approved, and I've disabled it. I need your team to check what it connected to, this morning if possible. I've sent you the details by email."*

Ravi: *"That's Owen's account, isn't it? Did he leave it open?"*
> *"It was set up for a one-day job and never got an end date. I think that's a process gap, not one person. The review should catch it."*

---

## Day 4: Practice exercises

### Section A: Emails

**A1.** (a) *VPN: can't connect since Monday's update, need a fix by Thursday* (b) *FYI: Ferrowave advisory, we're not affected (we run 5.x)* (c) *Firewall review: could we meet on Tuesday 12 May?*

**A2.** (a) *Hi Kev, ... Thanks* (or *Cheers*). (b) *Dear Dr Okafor, ... Kind regards*. (c) *Dear Sir or Madam,* (or *Hello,*) ... *Kind regards*. (d) *Hi Priya, ... Thanks* (or *Dear Priya, ... Kind regards*). (e) *Hi Owen, ... Thanks* (follow his lead: informal).

**A3.**
(a) *Hi Jess, could you send me the phishing report figures for the last week of April? Priya has asked me to prepare numbers for the board this week.*
(b) *Hi Ravi, could your team set up automatic deletion of old logs on FS-02? The backup has failed three times this month because the disk was full.*

**A4.** Examples:
(a) *Kev, could you have a look at alert 4471 when you get a minute?*
(b) *Hi Priya, could you approve the firewall change by 15:00, please? It closes the port we found this morning.*
(c) *I'd be grateful if you could send us your incident report by Friday 15 May.*
(d) *Dear Dr Okafor, would it be possible to have an extra week for my lab report? I was ill for four days last week, and I've attached a note from my doctor.*

**A5.**
(a) *Could you reply as soon as you can?*
(b) *I have a question about the new policy.*
(c) *I've attached the logs.*
(d) *We'll discuss it in this evening's meeting.*
(e) *Please let me know if you have any questions.*
(f) *Can we bring the call forward?*

### Section B: Replies, follow-ups and forwards

**B6.** (a) **To** (b) **CC** (c) **BCC** (d) **To** (e) **Neither**: don't send it to him. (Or forward it separately with *FYI, might interest you*: but not in the CC of a work email.)

**B7.** *Hi Owen, just following up on my request for proxy log access. We've had a new alert this morning that I can't investigate without it. Could you set it up today, if possible? Thanks, Bilal* (about 40 words)

**B8.** *Hi Kev, FYI: the supplier is patching their system on Saturday night, so their VPN connection to us will be down from 22:00 to 02:00 (last paragraph below). You're on nights then, so no need to escalate it as an outage. B*

**B9.**
> *Hi Graham,*
>
> *Thanks for reporting it. Here are your answers:*
>
> *1. Yes, it was phishing: a fake invoice that pretended to be from one of our suppliers.*
> *2. Yes, 14 people in Finance received it. Nobody clicked, and we've removed it from every mailbox.*
> *3. No, you don't need to do anything else.*
>
> *Your report helped us find it quickly. Thank you.*
>
> *Bilal*

**B10.**
> ***Subject:** VPN certificate: please renew before it expires on 20 May*
> *Hi Ravi, could your team renew the VPN certificate before it expires on 20 May? Thanks, Bilal*

> ***Subject:** Leaving drinks on Friday?*
> *Hi Ravi, are you coming to the leaving drinks for Jess's manager on Friday? Bilal*

### Section C: Chat

**C11.** (a) **email** (b) **call** (c) **chat** (d) **email** (e) **call**

**C12.**
(a) *Hi Kev, the SIEM isn't showing anything from FS-03 since 10:00. Could you check whether the log forwarder has stopped?*
(b) *Hi Marta, quick q: IT re-imaged MKT-LT-007 this morning. OK to close the ticket?*

**C13.** (a) *That's fine, thanks!* (b) *Any news on this?* (c) *I'll do it, I promise. Today.* (or *On it, it'll be done by 3.*) (d) *Thanks, got it.* (e) *OK, thanks!* (or 👍)

**C14.**
(a) *Hi Dan, I'm afraid I can't give admin rights: that needs IT's approval. If you tell me what you need to install, I can help you raise a request.*
(b) *I can finish one of them today, but not both. Which is more important: the April report or the supplier review? I'll do the other one tomorrow.*

**C15.**
(a) *Sorry, my mistake: I posted a user's phone number in the main channel. I've deleted it.*
(b) *Sorry that your laptop was cut off for three hours yesterday. Our security software wrongly thought it was infected. We've released it, and we're improving the rule so this doesn't happen again.*

### Section D: Incidents and escalation

**D16.** **Confirmed:** (a), (c), (e). **Suspected:** (b), (d). (For (d): *no data left* is a conclusion; unless you've checked every log, it's *we've seen no evidence that data left*.)
Example careful sentence: *The password **may have been** stolen in a leak at the supplier; **we don't know yet**.*

**D17.**
> *11:00 Update #3*
> *Status: contained*
> *What we know: `vendor-remote01` connected to one test server and scanned the network for 30 min. No data left the network. The supplier confirms nobody on their side used it.*
> *What we're doing: reviewing all six supplier accounts (Ravi's team).*
> *Next update: 13:00.*

**D18.**
> *@Marta Escalating: HR-LT-012 has been uploading to an unknown cloud storage site since 14:20 (about 900 MB so far). User is on leave, so I can't confirm it. Over the 500 MB rule. OK to isolate?*

**D19.** Example (about 150 words):
> ***To:** Priya Shah*
> ***CC:** Marta Nowak*
> ***Subject:** Incident: large upload from an HR laptop: laptop isolated, decision needed on telling HR*
>
> *Hi Priya,*
>
> *An HR laptop uploaded about 900 MB to an unknown cloud storage site this afternoon. Marta approved isolating it, and I isolated it at 14:42. The upload has stopped.*
>
> ***What we know:***
> *- The upload started at 14:20 from HR-LT-012.*
> *- The user is on leave today.*
>
> ***What we don't know yet:***
> *- who started the upload, or why. It could be someone using her laptop, malware, or a backup tool she set up before her leave.*
>
> ***Decision needed:*** *should we tell the Head of HR now, or after we've checked the laptop (about 16:30)? I'd suggest now, because the data may be personal.*
>
> *I'll update you by 16:30.*
>
> *Thanks,*
> *Bilal*

**D20.** Example (about 110 words):
> ***Subject:** Re: My laptop!!!*
>
> *Hi Lucy,*
>
> *I'm sorry you lost three hours of work yesterday, in the middle of a client proposal, and that nobody told you what was happening. That shouldn't have happened.*
>
> *Our security software thought your laptop might be infected, and it cut it off from the network to protect it. It was a false alarm. We should have called you straight away to explain.*
>
> *We've made two changes: from today, we'll always contact the user within ten minutes, and we're improving the rule that caused the false alarm.*
>
> *If it would help, I'm happy to call you to explain more.*
>
> *Kind regards,*
> *Bilal*

(Notice: he apologises for what was really wrong (no warning, no explanation), not for protecting the network. No *inconvenience*. No jargon. A concrete change.)

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1. (c)** Topic + what you need + when.
**2. (c)** A first email to a lecturer, with a title.
**3. (b)** In British English, *revert* means *go back to an earlier version*.
**4. (b)** Polite, clear, not too much.
**5. (b)** CC = people who need to know.
**6. (b)** It makes the other person stop and wait without knowing what you need.
**7. (b)** The next update time. (a) is a guess written as a fact; (c) is blame; (d) puts a secret in chat.
**8. (c)** Own it, fix it, once.

### Part B (2 marks each)

**9.** (½ each) (a) *I have a question about the report.* (b) *I've attached the file.* (c) *Can we bring the meeting forward?* (d) *Please let me know if you have any questions.*

**10.** (2) Example: *Hi Jess, quick one: Lucy reported an email at 10:15 asking her to log in to "Microsoft 365" on a strange website. Looks like credential phishing to me. Should I escalate it?* (1 for one message with the context; 1 for a clear question that can be answered quickly.)

**11.** (1 each) Examples:
(a) *Sorry, I can't share my password: it's against the policy, and everything done with it would be in my name. Could you ask the service desk for your own access?*
(b) *I can finish one of them today, but not both. Which one is more important? I'll do the other tomorrow.*

**12.** (2) Example: *Hi Owen, just following up on my request for the firewall logs. Could you send them today, if possible? I need them for an open investigation. Thanks, Bilal*

**13.** (1) Confirmed: (a), (c). Suspected: (b), (d). (1) Example: *The password **may have been** stolen in a phishing email, but **we haven't confirmed** this yet.*

### Part C (6 marks)

**14.** Examples.

**(a)** (about 40 words)
> *@Marta Escalating: `svc-payroll` logged in to the domain controller at 03:40. It should only ever use the payroll server. Payroll team not in until 09:00, so I can't confirm it. OK to disable the account?*

**(b)** (about 110 words)
> ***Subject:** Incident: payroll service account used on the domain controller: escalated, decision needed*
>
> *Hi Priya,*
>
> *The payroll system's service account, `svc-payroll`, logged in to our domain controller at 03:40 last night. It should only ever log in to the payroll server. I've escalated it to Marta.*
>
> ***What we know:*** *one login, at 03:40, to the domain controller.*
> ***What we don't know yet:*** *who used the account, or what it did there.*
>
> ***Decision needed:*** *can we disable `svc-payroll` now? This may stop payroll processing until we've checked it. Ravi, could your team check what it did on the domain controller?*
>
> *I'll update you by 09:30, after speaking to the payroll team.*
>
> *Thanks,*
> *Bilal*

Use the marking points. Check especially: Is the **status** in the subject? Are guesses marked as guesses? Does each request have an **owner**? Is there a **time** for the next update?
