# English Week 13, Day 3: Workshop: An Escalation Email and a Teams Message

**Type:** Workshop (practical)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, your templates from Day 2, a timer, your phone (to record yourself)

---

## Yesterday, today, tomorrow

- **Yesterday:** **chat messages**: chat, email or call; no naked *Hi*; asking for help in one message; escalating; saying no; apologising; incident updates (status, what we know, what we're doing, next update); tone. Bilal's *Hi* cost seven minutes. His *no* to Dan cost nothing.
- **Today:** the workshop. One real escalation, three channels: a **Teams message** to get help **now**, an **email** to make a **record** and ask for a **decision**, and a 30-second **phone call**. You'll study a model, fix two bad examples, and then write your own.
- **Tomorrow:** 20 practice exercises.

## Our story: vendor-remote01 (English, Chapter 63)

On Thursday morning, Bilal was doing something nobody enjoys: reviewing the list of accounts that could log in to the VPN. Two hundred and twelve names. Most were staff. Some were service accounts. Six were **suppliers**.

One of them stopped him: `vendor-remote01`.

He knew that name. It was the account Owen had created on 31 March, for the supplier who needed remote support: the same afternoon that rule 214 had been opened. Rule 214 had been closed on 2 April. Everybody had talked about rule 214.

Nobody had talked about `vendor-remote01`.

It was still enabled. It had no MFA. And according to the VPN log, it had logged in **last night**, at 23:50, from an IP address in a range that didn't belong to the supplier: 198.51.100.23. It had stayed connected for 41 minutes.

Bilal felt his heart speed up. *Maybe it's the supplier, working late from home.* Maybe. But a supplier account, no MFA, a strange IP, near midnight, and a connection into Northstar's network: that was exactly what Week 6's rules were for. *An admin account you can't confirm in 15 minutes: escalate.*

He didn't send *Hi Marta*.

He opened Teams and wrote one message. He read it once. He sent it. Then he opened a new email, because this needed a **decision** that wasn't his, from people who needed a **record**: Priya, because it was a security incident; Ravi, because the account belonged to his team; and Marta, in copy.

Marta replied in Teams within a minute: *Disable it now. I'm coming over.* Before she arrived, he had disabled the account and started writing the email.

It took him eleven minutes to write. Marta read it over his shoulder before he sent it. She changed one word: *hacked* to *used by someone else*, because, she said, *we don't know yet who used it, and Ravi will read "hacked" as "your team's fault"*.

Then he pressed *Send*.

> **Big question for you:** Bilal sent the same information three ways: a short chat message for speed, a longer email for a record and a decision, and (later) a phone call. Why not just one? What can each channel do that the others can't? In an emergency, what's the risk of using the **wrong** one?

---

## How to work today

1. **Choose the channel first.** Then write.
2. Keep Day 2's templates open, and Day 1's email shape.
3. **Confirmed vs suspected**: mark every fact before you write it.
4. Read every message **as the reader**: busy, maybe worried, maybe defensive.

---

## Task 1: Study a model pair (15 minutes)

Last year, Marta escalated a suspicious Finance login. Here are her Teams message and her email. Read both twice.

### The Teams message (to Priya, during the incident)

> *@Priya Escalating now: possible takeover of a Finance account (FIN-LT-031 user). Login from Romania at 14:02, 20 min after a login from Liverpool. MFA approved on her phone (she says she didn't). I've disabled the account. Need your OK to tell the Finance director. Can you call me?*

### The email (sent 20 minutes later)

> ***To:** Priya Shah*
> ***CC:** Head of Finance; Ravi Patel*
> ***Subject:** Incident: suspected takeover of a Finance account: account disabled, decision needed on payments today*
>
> *Hi Priya,*
>
> *As discussed by phone, we suspect that someone else has taken over the account of a Finance team member. We've disabled the account, and I need a decision from you about today's payments.*
>
> ***What we know (confirmed):***
> *- 13:42: the user logged in from Liverpool (normal).*
> *- 14:02: the same account logged in from Romania.*
> *- 14:02: an MFA request was approved on the user's phone. She says she approved it by mistake, without reading it.*
> *- 14:21: I disabled the account.*
>
> ***What we don't know yet:***
> *- what the attacker did between 14:02 and 14:21, in particular whether any payments or bank details were changed. Jess is checking the finance system's logs now.*
>
> ***Decision needed:*** *should Finance hold all outgoing payments until Jess has finished checking (about 16:00)? I recommend that we do, because the account had payment rights.*
>
> *I'll send an update by 16:30, or sooner if we find anything.*
>
> *Marta*

Answer in your notebook:

(a) What's in the Teams message that **isn't** in the email, and what's in the email that **isn't** in the Teams message? Why?
(b) The subject line has three parts. What are they?
(c) Find the **BLUF** sentence in the email. What two things does it tell Priya?
(d) Why does Marta separate *What we know (confirmed)* and *What we don't know yet*?
(e) Find the **decision** she needs. How does she make it easy for Priya to answer?
(f) Find the **careful promise**. Why *by 16:30, or sooner*?
(g) Marta writes *we suspect that someone else has taken over the account*, not *the account was hacked*. Why?

---

## Task 2: Fix two bad escalations (15 minutes)

### (a) A bad Teams message

> *Hi*
> *Are you there*
> *Something weird on the VPN*
> *I think we got hacked maybe??*
> *Pls check ASAP*

What's wrong? (Find **five** problems.) Then rewrite it as **one** message, using these facts: *a supplier account logged in at 02:10 from an unknown IP; 30 minutes connected; account has no MFA; you can't confirm it's the supplier*.

### (b) A bad escalation email

> ***Subject:** Issue*
>
> *Respected Sir,*
>
> *I hope this email finds you well. I am writing to inform you that while I was performing a review of the VPN accounts this morning, which is a task that is carried out on a monthly basis by the SOC, I observed that there was a supplier account which appears to have been utilised during the night from an IP address that is unknown to us, and it is my belief that this may possibly indicate that the account could potentially have been compromised by a threat actor. Kindly do the needful at the earliest.*
>
> *Regards*

What's wrong? Use the **ten-point diagnosis** (Week 12) **and** Day 1's email lesson. Find **at least eight** problems. (Don't rewrite it: Task 4 is your rewrite.)

---

## Task 3: Plan your escalation (15 minutes)

These are the facts of Bilal's case.

> - *Account: `vendor-remote01` (supplier remote support, created by IT on 31 March for a one-day job).*
> - *Still enabled. No MFA.*
> - *VPN login: last night, 23:50 to 00:31 (41 minutes).*
> - *Source IP: 198.51.100.23. The supplier's known IPs are in 203.0.113.0/24. This one isn't.*
> - *You can't reach the supplier: their support line opens at 09:00. It's 08:40.*
> - *You don't yet know what the account did on the network.*
> - *Week 6 rule: an admin or remote account you can't confirm within 15 minutes → escalate to Tier 2.*
> - *Marta (Tier 2) approved: disable the account now.*
> - *You disabled it at 08:47.*
> - *Decisions needed from others: Ravi: check what the account accessed (his team's servers, his account). Priya: whether to treat it as a security incident and tell the supplier formally; whether to review all six supplier accounts.*

**Plan:**

1. **Channels:** who gets a Teams message? Who gets the email (**To** and **CC**)? Who would you **call**, and when?
2. **Confirmed vs suspected:** sort every fact. Which words will you use for things you **don't** know? (*suspected, possible, we don't know yet, appears to*)
3. **The decision(s):** what exactly do you need from Ravi? From Priya? Write each as a question that can be answered with *yes*, *no* or a name.
4. **The subject line:** topic + status + what you need.
5. **The careful promise:** when is your next update? What will it contain?
6. **The danger:** which word could make Ravi defensive? (Hint: whose team created the account?) How will you write about the account without blame?

---

## Task 4: Write it (25 minutes)

### (a) The Teams message to Marta (**under 60 words**)

- **No naked *Hi*.** One message.
- @mention, *Escalating*, what you've seen, why it's serious, what you need.
- Use the facts as they were at **08:44**, **before** Marta's reply.

### (b) The email (**120 to 180 words**, not counting the subject and the greeting)

- **To / CC:** your choice from Task 3.
- **Subject:** topic + status + what you need.
- **Greeting** and **closing** for this team.
- **BLUF:** what happened, and what you've done, in the first one or two sentences.
- **Confirmed** and **not yet known**, clearly separated (short lists are fine).
- **Two decisions** or requests, each with an owner, each easy to answer.
- A **careful promise**: your next update, with a time.
- **No blame.** Plain English. No *Respected*, no *kindly do the needful*, no *threat actor*.

**Check both:**
- [ ] Could Marta answer the Teams message with one word?
- [ ] Would Priya know what happened and what she must decide, from the subject line and the first two lines?
- [ ] Is every guess marked as a guess?
- [ ] Does every request have an owner?
- [ ] Would Ravi feel attacked by any word?
- [ ] Is it under the word limit? (Count!)

---

## Task 5: Say it: a 30-second call to Ravi (10 minutes)

Ravi hasn't read his email yet. You call him at 08:55. He picks up: *"Ravi Patel."*

1. **Prepare** what you'll say, in four parts: **who you are** (one line), **what's happened** (two lines), **what you've done**, **what you need from him**.
2. Use **spoken** English: shorter sentences, simple links (*so, because, but*), and no reading of IP addresses unless he asks.
3. **Record** it. **30 seconds** maximum. Did you say the most important thing in the first ten seconds?
4. **Practise one reply.** Ravi says: *"That's Owen's account, isn't it? Did he leave it open?"* Answer him in **one** calm, blameless sentence.
5. **Record again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 13, escalation call to Ravi, 30 seconds, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Analysis** (Tasks 1 and 2) | many wrong | most questions answered; some problems found | Task 1 answered well; 5 Teams and 8+ email problems found |
| **Teams message** (Task 4a) | naked *Hi*, or vague | one message, but missing what you need, or too long | one message, under 60 words, clear, answerable in one word |
| **Email structure** (Task 4b) | no BLUF / vague subject | BLUF and a clear subject, but decisions unclear | subject with status and need; BLUF; confirmed vs unknown; clear decisions with owners; next update time |
| **Language** (Task 4b) | South Asian email phrases, long words, blame | one or two slips | plain, polite, British workplace English; careful words for guesses; no blame |
| **Speaking** (Task 5) | did not record | recorded once, or over 30 seconds | recorded twice, under 30 seconds, calm blameless reply practised |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Analysed Marta's model pair (Task 1).
- [ ] Fixed the bad Teams message, and diagnosed the bad email (Task 2).
- [ ] Planned the channels, facts, decisions and subject line (Task 3).
- [ ] Wrote the Teams message and the email, and checked them (Task 4).
- [ ] Recorded the call to Ravi twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**In an escalation, write two lists: "we know" and "we don't know yet".** It's the single most useful habit in incident writing. It stops you from turning guesses into facts, it shows the reader exactly where the investigation stands, and it makes the next update easy: you just move items from one list to the other. Managers trust people who are clear about what they **don't** know.

## Study tip

**Practise the 30-second call with no notes.** Pick any incident from this course (rule 214, StaffHub, MKT-LT-007, vendor-remote01). Set a 30-second timer and say the escalation out loud, as if on the phone: who you are, what's happened, what you've done, what you need. Do one a day this week. In a real incident, you won't have time to write a script. You'll need it already in your mouth.

---

## Connections: how today links to everything else

- **Week 4:** timelines: the confirmed facts, with times.
- **Week 6:** escalation rules, careful promises, and *If you're not sure, ask*.
- **Week 11:** honest language: *we suspect*, not *was hacked*; owners for every action; blameless writing.
- **Week 12:** BLUF, plain English, the ten-point diagnosis.
- **Days 1 and 2:** emails and chat.
- **Week 17:** security reports: the full, formal version of what you wrote today.
- **Week 21:** incident communication: updates for managers, customers and the board.

## End of English, Chapter 63

Ravi called back four minutes after the email arrived, before Bilal had even prepared his call.

"I've read it," he said. "Thanks for saying *used by someone else*. My first thought was that Owen had been careless again." A pause. "But it was me. I asked him to create it, and I never put a date on it to remove it. That's a process problem, not an Owen problem."

By eleven o'clock, Ravi's team had found what the account had done: it had connected to one server, a test machine with nothing on it, scanned the network for 30 minutes, and then disconnected. No data had left. The supplier confirmed that nobody on their side had used the account since 31 March. Somebody had found the password, probably from a leak at the supplier, and tried it.

By the afternoon, all six supplier accounts were under review. Priya had sent one line to the whole IT department:

> *From today, every supplier account must have an end date and MFA. No exceptions. Thank you to the SOC for catching this one.*

Marta forwarded it to Bilal with no comment except a small yellow sticky-note emoji.

That evening, he found an old email in his Sent folder. It was his first escalation, from February: the one about Nadia and the 15-minute rule. He read it, and then he read today's. The facts were similar. The English wasn't.

His February self had written: *Kindly note that the alert is of serious nature and may please be looked into at the earliest.*

His May self had written: *We suspect that someone other than the supplier used this account last night. I've disabled it. I need your decision on two things by 10:30.*

He didn't delete the old one. He moved it into a folder called *Before*.

---

## A word for you before you sleep

Today you did one of the most important things a junior analyst ever does: you escalated a real-looking incident, fast and clearly, in the right channels, with facts and guesses separated, decisions asked for, and no blame. That's not just English. That's professional judgement, **expressed** in English. In the story, Bilal's clear escalation helped Ravi admit his own mistake, because it didn't attack him. Clear, kind writing makes honest people braver. Tomorrow: practice.

---

## Notes (hard words explained)

- **Supplier:** a company that provides goods or services to another company (here, an IT company that supports one of Northstar's systems).
- **Service account:** an account used by a program or system, not by a person.
- **/24:** (in an IP range like *203.0.113.0/24*) a way of writing a block of 256 IP addresses, from 203.0.113.0 to 203.0.113.255.
- **End date:** (for an account) the date on which an account is automatically disabled.
