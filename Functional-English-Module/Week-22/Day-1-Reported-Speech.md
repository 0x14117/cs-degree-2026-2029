# English Week 22, Day 1: After the Incident (1): Reported Speech and Witness Statements

**Type:** Lecture (grammar, with writing practice)
**Time:** about 1 hour 45 minutes
**You need:** your English notebook, two pens of different colours, your phone (to record yourself), and your grammar card

---

## Yesterday, today, tomorrow

- **Last week:** **getting the job**: the advert as questions, a UK CV of achievements, a cover letter with evidence, *Tell me about yourself*, STAR with *I* in the action, honest weaknesses and mistakes, and never bluffing. Bilal had his interview, explained Kerberos with a cinema ticket, and then, before he could open the result, the Leeds file server started encrypting.
- **Today:** **reported speech**: how to write down accurately what people **said**, **asked** and **told you to do**: tense changes (and when not to change), time and place words, reported questions, reporting verbs (and why *claimed* and *admitted* are dangerous in an incident report), and how to **interview a witness** and write a **statement**.
- **Tomorrow:** the **third conditional** and **modal perfects** (*If the account had had MFA, the attacker couldn't have logged in*), and the **blameless** language of a post-incident review.

## Our story: What she said (English, Chapter 106)

The incident lasted fifty-four hours.

At 15:19 on Friday, Owen pulled the network cable out of the Leeds file server with his own hand, because remote isolation was taking too long. At 15:22, Kev disabled the VPN account the attacker had used. At 15:40, Priya declared a major incident. At 16:30, they found the ransom note, a text file called *README_RESTORE.txt*, in every encrypted folder. Priya read it once, and said: "We don't pay. We restore." Nobody argued.

The backups had been restore-tested in September, by someone who hadn't set them up. Priya's rule. On Saturday morning, the restore began. On Sunday evening, at nine o'clock, it finished. At nine on Monday morning, forty people in Leeds opened their files as if nothing had happened, except for the work they'd done on Friday, which was gone.

On Monday afternoon, Priya gave Bilal a job.

"I need statements," she said. "From Diane in Leeds, who saw it first. From Harbourline, whose account was used. From Owen. I want to know exactly what each person saw, did and said, with times." She paused. "Write what they **said**, Bilal. Not what you think happened. Not what you think they **meant**. If you think something, write it separately, and label it."

He called Diane Hughes, the Leeds office manager, at two o'clock. She sounded tired, and something else. Guilty.

"I think it was my fault," she said, before he'd asked anything. "On Wednesday, I got an email about a parcel, and I clicked the link, and nothing happened, so I forgot about it. And then on Friday..." Her voice broke slightly. "I've been awake all weekend thinking it was me."

Bilal wrote it down. Then he stopped, and looked at what he'd written:

> *Diane said that she had caused the incident by clicking a phishing link.*

That wasn't what she'd said. She'd said she **thought** it was her fault. She'd said she'd clicked a link **on Wednesday**. The rest was his sentence, not hers.

He crossed it out, and wrote:

> *Diane said that she thought the incident might have been her fault. She said that on Wednesday 14 October she had received an email about a parcel and had clicked a link in it, and that nothing had appeared to happen.*

Then, on a separate line, labelled ***Analyst note:***, he wrote: *Check Wednesday's email and proxy logs for Diane's laptop. Compare with the time and source of the attacker's VPN login.*

He checked. It took forty minutes. The parcel email had been a real phishing email, and Diane had clicked. But the link had been blocked by the web filter, and nothing had been downloaded. The attacker had logged in on **Thursday** at 02:14, through the VPN, using a Harbourline Facilities account, from an address that had nothing to do with Diane.

He rang her back.

"Diane," he said, "you told me you thought it was your fault. I've checked. It wasn't. The link you clicked was blocked. The attacker came in a different way, a day later." He paused. "And thank you for telling me. If you hadn't, we'd have had to wonder."

There was a long silence on the line. Then a sound that might have been laughing, or crying, or both.

> **Big question for you:** Bilal's first sentence (*Diane said that she had caused the incident*) turned *I think it might be my fault* into *I did it*. It was only one small change. Why are small changes in reported speech so dangerous in an investigation? Can you think of a time when someone reported what you said and changed its meaning, even slightly?

---

## Today's goals

By the end of today, you will be able to:

1. Report **statements** accurately, with the correct **tense changes**, and know when **not** to change the tense.
2. Change **time, place and pronoun** words correctly (*yesterday* → *the day before*).
3. Report **questions** (*She asked whether...*) with the correct word order.
4. Report **requests, instructions and advice** (*He told me to... / She asked us not to...*).
5. Choose **reporting verbs** accurately, and avoid verbs that add judgement (*claimed, admitted*).
6. **Interview a witness** and write a clear, neutral **witness statement** with times.

---

## Part 1: Why reported speech matters in security

After an incident, much of the evidence is **what people said**: the user who clicked, the office manager who saw strange file names, the supplier who shared a password, the engineer who isolated the server. You'll write it in:

- **witness statements** and **interview notes**;
- the **timeline** of an incident report;
- **emails** to managers (*Harbourline confirmed that...*);
- **minutes** of meetings (*Priya asked whether...*).

If you report it **inaccurately**, you may blame the wrong person, miss the real cause, or create a legal problem. Reported speech isn't just grammar here. It's evidence.

### Direct speech vs reported speech

| Direct speech (exact words) | Reported speech (indirect) |
|---|---|
| Diane: *"I clicked a link on Wednesday."* | *Diane said (that) she **had clicked** a link on Wednesday.* |
| Owen: *"I'm isolating the server now."* | *Owen said (that) he **was isolating** the server.* |

Use **direct speech** (quotation marks) when the **exact words matter**: a ransom note, a threat, a key admission, a precise instruction. Use **reported speech** for everything else. In statements, you can mix them: *Diane said that she had been "awake all weekend".*

---

## Part 2: Tense changes (backshift)

When the reporting verb is in the **past** (*said, told, explained*), the verb in the reported clause usually moves **one step back** in time.

| Direct speech | Reported speech |
|---|---|
| present simple: *"The server **is** down."* | past simple: *He said the server **was** down.* |
| present continuous: *"I'**m restoring** it."* | past continuous: *He said he **was restoring** it.* |
| present perfect: *"I'**ve disabled** the account."* | past perfect: *He said he **had disabled** the account.* |
| past simple: *"I **clicked** the link."* | past perfect: *She said she **had clicked** the link.* (or past simple, if the time is clear) |
| past continuous: *"I **was working** on the budget."* | past perfect continuous: *She said she **had been working** on the budget.* |
| *will*: *"It **will** take two days."* | *would*: *He said it **would** take two days.* |
| *can*: *"I **can** see the logs."* | *could*: *She said she **could** see the logs.* |
| *may*: *"It **may** be the supplier account."* | *might*: *He said it **might** be the supplier account.* |
| *must* (obligation): *"We **must** report it."* | *had to* (or *must*): *She said they **had to** report it.* |

These **don't** change: *would, could, might, should, ought to*, and the **past perfect**.

> *"We **should** have tested it."* → *He said they **should** have tested it.*

### When you don't need to backshift

1. **The situation is still true now:**
   *"Our backups **are** stored offline."* → *She said the backups **are** stored offline.* (They still are.) Backshifting (*were*) is also correct, but keeping the present makes it clear that it's still true.
2. **The reporting verb is in the present** (you're reporting something just said, or something written and still current):
   *Harbourline **says** that three engineers **share** the account.* / *The vendor's advisory **states** that version 7.2.5 **fixes** the issue.*
3. **The past simple is clear** with a time expression:
   *She said she **clicked** the link on Wednesday.* (Many people prefer this in speech. In a formal statement, *had clicked* is safer.)

> **Rule for incident writing:** if changing the tense could make a reader think something **is no longer true** when it still is (or the opposite), choose the tense that's **accurate**, not the one the rule suggests.

---

## Part 3: Time, place and pronoun changes

The words that point to "now" and "here" change when you report later, somewhere else.

| Direct | Reported (later) |
|---|---|
| *today* | *that day* |
| *yesterday* | *the day before* / *the previous day* |
| *tomorrow* | *the next day* / *the following day* |
| *last week* | *the week before* / *the previous week* |
| *next week* | *the following week* |
| *now* | *then* / *at that point* / *at that time* |
| *ago* | *before* / *earlier* |
| *this (morning, file)* | *that (morning, file)* |
| *here* | *there* |

**But** in incident writing, the clearest choice is usually a **date and time**:
- *Diane: "I clicked it yesterday."* (said on Thursday 15 October) → *Diane said she had clicked it on Wednesday 14 October.* ✅ Much clearer than *the day before*.

**Pronouns** change to match who is speaking and who is reporting:
- *Owen: "**I** pulled **my** cable out."* → *Owen said **he** had pulled **the** cable out.*
- *Priya to Bilal: "**You** should write it up."* → *Priya told **me** I should write it up.*

---

## Part 4: Reported questions

### Yes/no questions → *asked whether / if*

| Direct | Reported |
|---|---|
| *"Was the account shared?"* | *I asked whether the account **had been** shared.* |
| *"Do you use MFA?"* | *I asked if they **used** MFA.* |
| *"Can you send me the logs?"* | *Owen asked whether I **could** send him the logs.* |

### *Wh-* questions → *asked + wh- word*

| Direct | Reported |
|---|---|
| *"When **did you notice** it?"* | *I asked her when **she had noticed** it.* |
| *"Who **has** the password?"* | *I asked who **had** the password.* |
| *"Why **didn't anyone** tell us?"* | *Kev asked why **nobody had told** them.* |

> ⚠️ **Word order:** in a reported question, the word order is like a **statement**, not a question. No *do / does / did*, and no question mark.
> ❌ *I asked her when did she notice it?*
> ✅ *I asked her when she had noticed it.*

This is the same rule as **indirect questions** (Week 2: *Could you tell me where the server is?*). It's one of the most common mistakes for Urdu and Pashto speakers, because the question word stays in place and the word order doesn't change in those languages.

**Whether** is more formal than **if**, and it's clearer in writing (*if* can also mean a condition). Use *whether* in statements and reports.

---

## Part 5: Reported requests, instructions and advice

| Direct | Reported | Pattern |
|---|---|---|
| *"Please send me the logs."* | *She **asked me to send** her the logs.* | ask + object + **to** + verb |
| *"Disconnect the server."* | *Priya **told** Owen **to disconnect** the server.* | tell + object + **to** + verb |
| *"Don't restart it."* | *Kev **told** them **not to restart** it.* | tell + object + **not to** + verb |
| *"You should change your password."* | *I **advised** her **to change** her password.* | advise + object + **to** + verb |
| *"Let's restore from Thursday's backup."* | *Fraser **suggested restoring** from Thursday's backup.* / *Fraser **suggested that** they **(should) restore**...* | suggest + **-ing** / suggest **that** + subject + (should) + verb |
| *"Remember to log the time."* | *Marta **reminded** me **to log** the time.* | remind + object + **to** + verb |

> ⚠️ ❌ *She suggested me to restore it.* ✅ *She suggested restoring it.* / *She suggested that I restore it.* (*Suggest* never takes object + *to*.)
> ⚠️ ❌ *He said me to wait.* ✅ *He told me to wait.* / *He said that I should wait.* (*Say* doesn't take a person directly; *tell* does.)

---

## Part 6: Reporting verbs, and the danger of judgement

*Said* and *told* are neutral. Other reporting verbs add **meaning**: they tell the reader what the writer thinks. In an incident report, that can be unfair, or even legally risky.

| Verb | Pattern | What it adds | Use in incident notes? |
|---|---|---|---|
| ***said, stated, reported*** | (that) + clause | nothing: neutral | ✅ the default |
| ***explained*** | (that) + clause | it was a reason or clarification | ✅ |
| ***confirmed*** | (that) + clause | it agrees with something already known | ✅ (only if it really was confirmation) |
| ***mentioned*** | (that) + clause | it was said briefly, perhaps in passing | ✅ |
| ***estimated*** | (that) + clause | it's approximate | ✅ useful for times and numbers |
| ***recalled / remembered*** | (that) / -ing | from memory (may not be exact) | ✅ |
| ***agreed*** | to + verb / that | they accepted something | ✅ |
| ***warned*** | (someone) that / not to | there was a danger | ✅ if they really did |
| ***claimed*** | (that) | **the writer doubts it** | ❌ avoid: suggests the person may be lying |
| ***admitted*** | (that) / -ing | **it was something wrong or embarrassing** | ❌ avoid: suggests guilt |
| ***denied*** | -ing / that | they said something wasn't true, usually an accusation | ⚠️ only if they were directly asked and said no |
| ***insisted*** | (that) | they said it strongly, perhaps against resistance | ⚠️ adds emotion |
| ***blamed*** | someone **for** -ing | they said someone else was responsible | ⚠️ only if they actually did |

Compare:

> ❌ *The Harbourline engineer **admitted** that three people **had shared** the password.*
> ✅ *The Harbourline engineer **said** that three engineers **had shared** the password.*

> ❌ *Diane **claimed** that nothing had happened when she clicked.*
> ✅ *Diane **said** that nothing **had appeared** to happen when she clicked.*

The facts are the same. The first versions **judge** the person. A blameless review (tomorrow) never uses *admitted* or *claimed* about a person.

---

## Part 7: Interviewing a witness and writing a statement

### Asking

- **Open questions first:** *Can you tell me what you saw on Friday afternoon? / What happened next?* Let them talk.
- **Then specific questions:** *What time was that, roughly? / What exactly did the message say? / Who else saw it?*
- **Not leading:** ❌ *You clicked the link, didn't you?* ✅ *Did you click anything in the email?* A leading question puts your words in their mouth.
- **Separate seeing from thinking:** *What did you see?* vs *What do you think caused it?* Both are useful. Write them separately.
- **Check:** *So, just to check: you noticed the file names change at about three o'clock, and you rang the help desk straight away?* (Week 19)
- **End with:** *Is there anything else you think we should know?* (People often say the most important thing last.)

### Writing the statement

> **Witness statement: Diane Hughes, Office Manager, Leeds**
> **Taken by:** Bilal Khan, SOC Analyst, by phone, Monday 19 October 2026, 14:00–14:25
>
> Diane said that at approximately 15:00 on Friday 16 October she had been working on the monthly budget spreadsheet on the shared Finance drive. She said that she had noticed that the file names in the folder had started to change, and that each one now ended in *.lck*. She said that she had tried to open one of the files and that it had not opened.
>
> She said that she had rung the IT help desk at about 15:03, and that the person who answered had told her not to open any more files and to unplug her laptop from the network, which she had done.
>
> She said that she thought the incident might have been her fault. She explained that on Wednesday 14 October she had received an email about a parcel delivery, had clicked a link in it, and that nothing had appeared to happen.
>
> *Analyst note (not part of the statement): the Wednesday email was a phishing email; the link was blocked by the web filter (proxy log, 14 Oct, 11:52). No evidence that it was connected to the incident. The attacker's first access was a VPN login on 15 Oct, 02:14, using a Harbourline Facilities account.*

**Notice:**
- **Who, how, when** the statement was taken.
- **Approximate times** marked as approximate (*at approximately, at about*).
- **Neutral verbs** (*said, explained*), backshifted tenses, **dates** instead of *yesterday*.
- What she **saw** and what she **thought** are both there, and clearly separate.
- The analyst's own conclusions are **labelled** and kept **outside** the statement.

---

## Summary (read twice)

- **Reported speech is evidence.** A small change of meaning can blame the wrong person.
- **Backshift** after a past reporting verb: *is → was; is doing → was doing; has done / did → had done; will → would; can → could; may → might; must → had to*. *Would, could, might, should* and past perfect don't change.
- **Don't backshift** if it's still true and you want to make that clear, or the reporting verb is present (*Harbourline says...*). **Accuracy beats the rule.**
- **Time and place:** *yesterday → the day before*, *tomorrow → the next day*, *now → then*, *here → there*. In incident writing, use **dates and times**.
- **Questions:** *asked whether / if...*; *asked when / who / why...* + **statement word order**, no *did*, no question mark.
- **Requests and advice:** *asked / told / advised / reminded + someone + (not) to + verb*; *suggested + -ing* or *suggested that + (should)*. *Told me*, not *said me*.
- **Reporting verbs:** *said, stated, reported, explained, confirmed, estimated* = neutral. ***Claimed, admitted*** = judgement: avoid in incident notes.
- **Witnesses:** open questions → specific → not leading; separate **saw** from **thought**; check; *Anything else?* **Statement:** who/how/when; approximate times; neutral verbs; analyst notes **separate**.

---

## Checklist: tick when done

- [ ] Reported five statements with the correct backshift, and found one where keeping the present tense is clearer.
- [ ] Changed five time and place words, and then replaced them with dates.
- [ ] Reported three questions with statement word order.
- [ ] Reported three instructions with *told / asked / advised + to*.
- [ ] Rewrote two sentences that used *claimed* or *admitted* to be neutral.
- [ ] Wrote a short witness statement (150 words) about something that happened to someone I know.
- [ ] Added five new words or phrases to my vocabulary notebook.

## Skill tip

**Write what they said before you write what you think.** In any investigation, write the person's words (or a faithful report of them) **first**, in one place, and your own analysis **afterwards**, in another place, clearly labelled. Bilal's *Analyst note* line is the habit. It protects the witness from your assumptions, protects you from your own first theory, and protects the investigation if anyone reads it later, including lawyers, regulators or the person themselves. Diane's *I think it was my fault* was important evidence. It just wasn't evidence of what she thought it was.

## Study tip

**Report one conversation a day.** Each evening, choose one short conversation from your day (at work, at university, at home). Write three sentences about it in reported speech: one statement (*She said that...*), one question (*He asked whether...*), one instruction or request (*My manager asked me to...*). Then check the tense, the word order and the verb. It takes three minutes. After two weeks, the patterns will be automatic, and you'll start noticing when other people report things inaccurately.

---

## Revision questions

1. Report these, as if you're writing on Monday about something said on Friday: (a) Owen: *"I'm pulling the cable out now."* (b) Kev: *"I've disabled the VPN account."* (c) Priya: *"We won't pay."* (d) Fraser: *"The backups can be restored by Sunday."*
2. *"Our backups are stored offline."* Report it in **two** ways. When would you choose each one?
3. Report these questions: (a) *"When did you first notice the file names?"* (b) *"Did anyone else have the password?"* (c) *"Why didn't the alert fire earlier?"*
4. Correct the mistakes: (a) *She suggested me to restart it.* (b) *He said me to wait.* (c) *I asked him where was the server.* (d) *She told that she had clicked the link.*
5. Rewrite neutrally: (a) *The engineer admitted that the password was on a card in the van.* (b) *Diane claimed she hadn't downloaded anything.*
6. Write three questions to ask a user who reported a strange pop-up: one **open**, one **specific** (time), and one **checking** question. Then write one **leading** question you should **not** ask.
7. Why did Bilal put his conclusion about Diane's email in an *Analyst note*, and not in her statement?

## Homework

1. **A statement from real life.** Ask a friend or relative to tell you about a time something went wrong with technology (a lost phone, a hacked account, a scam message). Take notes. Then write a 150 to 200-word statement in reported speech, with approximate times and neutral verbs, and a separate *Note* with your own analysis.
2. **Verb hunt.** Read one news article about a cyber attack. Underline every reporting verb (*said, claimed, confirmed, admitted, warned...*). For each one, ask: is this neutral, or does it show what the journalist thinks?
3. **Record yourself** reporting the story of Diane's phone call to a friend, in two minutes, using at least five different reporting verbs correctly.

---

## Connections: how today links to everything else

- **Week 5:** the present perfect and past simple: the tenses that move back.
- **Week 6:** the future (*will → would*).
- **Week 4:** past simple and past continuous: the tenses you report into (and timelines).
- **Week 11:** the passive and honest grammar: *Mistakes were made*.
- **Week 2:** indirect questions: the same word order. **Week 13:** polite questions in emails.
- **Week 15:** reporting what sources say: *Visser and de Wit (2025) suggest that...*
- **Week 19:** clarifying and checking: the witness interview.
- **Tomorrow:** the third conditional and blameless language.
- **Week 24:** the incident report and the board.

## End of English, Chapter 106

At five o'clock, Bilal had three statements, two pages of timeline, and one email he still hadn't mentioned to anybody.

He'd opened it at 02:40 on Saturday morning, in the SOC, while the restore progress bar crawled from 31% to 32%. He'd been too tired to be careful, and too tired to be nervous.

> *Dear Bilal,*
> *I am delighted to offer you the permanent position of SOC Analyst (Level 1)...*

He'd read it twice. Then he'd put the phone back on the desk, face down, and gone back to the restore, because there was nothing else to do at 02:40 in the morning except the next thing.

He hadn't told anyone. It hadn't seemed like the right weekend.

At five past five, Priya walked past his desk, on her way to another meeting about the incident. She didn't stop. She said, without turning her head:

"You can accept it, you know. Joanne's waiting."

And then, already halfway down the corridor:

"Congratulations, Bilal. You earned it at the interview. You proved it this weekend."

He opened the email again, and pressed *Reply*.

> *Dear Joanne,*
> *Thank you very much. I am delighted to accept.*

He read it twice, checked the sign-off, and sent it.

---

## A word for you before you sleep

Today you learned to carry other people's words accurately: to move tenses back, or keep them when the truth is still true; to turn *yesterday* into a date; to report questions with statement word order; to report instructions with *told / asked + to*; and to choose verbs that don't judge. You also learned to interview a witness and keep their words separate from your own theories. In the story, a single changed word nearly turned *I think it might be my fault* into *I did it*, and checking it gave a frightened woman her weekend back. Tomorrow: the grammar of what **would have** happened, and how to write about mistakes without blaming anyone.

---

## Notes (hard words explained)

- **Reported speech (indirect speech):** telling someone what another person said, without using their exact words.
- **Backshift:** moving a verb one step back in time in reported speech (*is → was*).
- **Reporting verb:** a verb that introduces reported speech (*said, told, asked, explained*).
- **Witness statement:** a written record of what a person saw, heard or did.
- **Leading question:** a question that suggests the answer you want (*You clicked it, didn't you?*).
- **Isolate (a server):** to disconnect it from the network so an attack can't spread.
- **Major incident:** a serious incident that needs a special, coordinated response.
- **Ransom note:** a message from attackers demanding payment.
- **Restore (from backup):** to bring data back from a saved copy.
- **Restore-tested:** checked by actually restoring a backup, to prove that it works.
- ***.lck***: (here) a file extension added by the ransomware to encrypted files (fictional).
- **Web filter / proxy:** a system that checks and can block the websites people visit.
