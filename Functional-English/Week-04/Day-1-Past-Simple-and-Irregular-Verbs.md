# English Week 4, Day 1: The Past Simple and Irregular Verbs

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Last week:** the present tenses: the **present simple** (how things work: *The SIEM **collects** logs*) and the **present continuous** (what's happening now: *Someone **is scanning** the VPN*). State verbs. Bilal explained DNS in a seminar.
- **Today:** the **past simple**: *The user **clicked** the link. The attacker **got** in.* Regular verbs (*-ed*), how to say *-ed*, and the **40 irregular verbs** you'll use most in security.
- **Tomorrow:** the **past continuous** (*While the backup **was running**, the server **crashed***) and how to build an **incident timeline**.

## Our story: The invoice (English, Chapter 16)

On Monday morning, Marta closed the door of the small meeting room and opened a folder on the big screen. It said: **INC-2025-0417. CONFIDENTIAL.**

"Last year," she said, "we lost eighteen thousand pounds in one afternoon. Nobody hacked a server. Nobody broke a firewall. Somebody sent an email, and somebody else believed it." She looked at Bilal. "I want you to read the timeline. Then I want you to tell me the story. In English. In the past."

Bilal read it twice. It was a **business email compromise**[N1]. An attacker stole the password of a supplier's accountant, in another company. He read their emails for three weeks, quietly. Then, when Northstar's monthly invoice was due, he sent an email from the supplier's real account to Northstar's Finance team: *Our bank details have changed. Please pay this month's invoice to the new account.* Sarah in Finance paid it. Eighteen thousand pounds. To a bank account in another country.

Bilal looked up. "Okay. I tell it."

"Go."

"So. Last year, an attacker **stealed** the password of the accountant. He **readed** the emails for three weeks. Then he **sended** an email to Sarah. He **sayed** that the bank details **changed**. And Sarah **payed** the money. Eighteen thousand pounds. Then, two weeks after, the real supplier **calls** and **ask** about the money, and everybody **understand**..."

He stopped. Marta was writing on a sticky note. She held it up. It had six words on it:

***stole. read. sent. said. paid. understood.***

"You know the story," she said. "You told it well: in order, with the important facts. But English has about two hundred verbs that don't follow the *-ed* rule. And the ones we use most in security, *steal, send, pay, find, get, take, lose*, are almost all irregular." She tapped the note. "Bad luck. Or maybe English is a criminal too."

> **Big question for you:** Nobody "hacked" anything in this attack. The attacker just read emails, waited, and wrote one convincing message. Sarah did exactly what her job said: she paid an invoice. So who made the mistake? And if the weakest part of a system is a human being who trusted an email, is that a technical problem, or a human one?

---

## Today's goals

By the end of today, you will be able to:

1. Use the **past simple** for finished actions at a time in the past.
2. Spell **regular** past forms correctly: *clicked, logged, tried, stopped*.
3. **Say** the *-ed* ending correctly: */t/, /d/, /ɪd/*.
4. Use the **40 most useful irregular verbs** for security.
5. Make **negatives and questions** in the past: *didn't + basic verb*; *Did...?*; *was/were*.
6. Tell a **short story of an incident**, in order.

---

## Part 1: When do we use the past simple?

The **past simple**[N2] is for actions and situations that **finished** in the past, usually at a **known time**.

| Example | When? |
|---|---|
| *The user **clicked** the link **at 14:05**.* | a clear time |
| *We **patched** the server **yesterday**.* | |
| *The attack **started** **two hours ago**.* | |
| ***Last year**, we **lost** £18,000.* | |
| *I **studied** at college in Mardan **from 2022 to 2024**.* | a finished period |

### Past time words

| Phrase | Example |
|---|---|
| ***yesterday*** | *yesterday, yesterday morning, the day before yesterday* |
| ***last*** + time | *last night, last week, last month, last year, last Monday* (no *the*: ❌ *the last week*) |
| time + ***ago*** | *ten minutes ago, two days ago, a year ago* (from **now**, back into the past) |
| ***in*** + year/month | *in 2025, in March* |
| ***on*** + day/date | *on Monday, on 4 March* |
| ***at*** + clock time | *at 14:05, at midnight* |
| ***when*** + past event | *when I was at college* |

**Watch out for *ago*:**
- ✅ *The attack started **two days ago**.*
- ❌ *The attack started **before two days**.* (a very common translation from Urdu *do din pehle*)
- ❌ *The attack started **two days before**.* (this means something different: two days before **another** past event)

---

## Part 2: Regular verbs: -ed

Most verbs make the past simple with ***-ed***. The form is the **same for every subject**: *I, you, he, she, it, we, they* all **clicked**. No **-s** problems in the past!

### Spelling

| Verb | Rule | Examples |
|---|---|---|
| most verbs | add **-ed** | *click → clicked, block → blocked, open → opened, request → requested* |
| ends in **-e** | add **-d** | *delete → deleted, use → used, update → updated, encode → encoded* |
| consonant + **-y** | **-y → -ied** | *try → tried, copy → copied, deny → denied, query → queried, reply → replied* |
| vowel + **-y** | add **-ed** | *deploy → deployed, play → played, destroy → destroyed* |
| short verb: consonant-vowel-consonant (stress at the end) | **double** the last letter | *stop → stopped, log → logged, drop → dropped, scan → scanned, plan → planned, permit → permitted* |

(Like *-ing*: *open → opened*, *visit → visited*: no doubling, because the stress is at the start.)

### Saying -ed: three sounds

This is important for **speaking**. Many learners say *-ed* as an extra syllable every time: *click-ed, block-ed*. Native speakers don't.

| Sound | When | Examples | Syllables |
|---|---|---|---|
| **/t/** | after *p, k, s, sh, ch, f, x* sounds | *clicked* = **clikt**, *blocked* = **blokt**, *stopped*, *pushed*, *fixed*, *hashed* | **same** as the verb |
| **/d/** | after most other sounds | *logged* = **logd**, *opened*, *allowed*, *saved*, *deployed*, *tried* | **same** as the verb |
| **/ɪd/** | **only** after ***t*** and ***d*** | *deleted* = **de-LEE-tid**, *added*, *uploaded*, *encrypted*, *started*, *loaded* | **one more** |

So: *click* (1 syllable) → *clicked* (**1** syllable, *clikt*). *Delete* (2) → *deleted* (**3**, *de-lee-tid*).

> 💭 **Pause and think:** Say *I blocked the IP* twice: once as *block-ed* (two syllables), once as *blokt* (one). The second one sounds much more natural, and also **faster**. Small sounds like this are a big part of why native speech seems fast: they don't say extra syllables we expect.

---

## Part 3: The 40 irregular verbs you need most

**Irregular**[N3] verbs don't use *-ed*. You have to learn them. The good news: you already know many of them from reading. The bad news: you have to **use** them correctly, without thinking.

Here are **40** that you'll use again and again in security, study and work. The third column is the **past participle**: you'll need it in Week 5. Learn all three now.

### Group 1: the most important (learn these first)

| Base | Past simple | Past participle | Security example |
|---|---|---|---|
| be | **was / were** | been | *The server **was** down.* |
| have | **had** | had | *The user **had** a weak password.* |
| do | **did** | done | *We **did** a full scan.* |
| get | **got** | got (UK) | *The attacker **got** in through the VPN.* |
| go | **went** | gone | *The server **went** offline at 3 a.m.* |
| make | **made** | made | *Someone **made** a new admin account.* |
| take | **took** | taken | *They **took** 4,000 customer records.* |
| send | **sent** | sent | *The attacker **sent** a phishing email.* |
| find | **found** | found | *Jess **found** malware on the laptop.* |
| know | **knew** | known | *Nobody **knew** about the old server.* |

### Group 2: attacks and incidents

| Base | Past simple | Past participle | Example |
|---|---|---|---|
| steal | **stole** | stolen | *They **stole** the accountant's password.* |
| break | **broke** | broken | *The update **broke** the login page.* |
| lose | **lost** | lost | *We **lost** £18,000.* |
| pay | **paid** | paid | *Finance **paid** the fake invoice.* |
| buy | **bought** | bought | *The attacker **bought** a similar domain.* |
| sell | **sold** | sold | *They **sold** the data on a forum.* |
| hide | **hid** | hidden | *The malware **hid** in a system folder.* |
| spread | **spread** | spread | *The worm **spread** to 30 computers.* |
| leave | **left** | left | *The attacker **left** a backdoor.* |
| begin | **began** | begun | *The attack **began** at midnight.* |
| run | **ran** | run | *The user **ran** the file.* |
| put | **put** | put | *Someone **put** a USB stick in the laptop.* |
| set | **set** | set | *I **set** a new password.* |
| shut | **shut** | shut | *We **shut** down the server.* |
| catch | **caught** | caught | *The EDR **caught** the malware.* |

### Group 3: communication and thinking

| Base | Past simple | Past participle | Example |
|---|---|---|---|
| say | **said** | said | *She **said** the email looked normal.* |
| tell | **told** | told | *He **told** us about the call.* |
| speak | **spoke** | spoken | *I **spoke** to the user.* |
| write | **wrote** | written | *Marta **wrote** the report.* |
| read | **read** (say *red*) | read (*red*) | *I **read** the logs.* |
| think | **thought** | thought | *We **thought** it was a false positive.* |
| understand | **understood** | understood | *Then we **understood** what happened.* |
| see | **saw** | seen | *Kev **saw** the alert first.* |
| hear | **heard** | heard | *I **heard** about it on Monday.* |
| feel | **felt** | felt | *The user **felt** terrible.* |
| forget | **forgot** | forgotten | *He **forgot** his password.* |
| choose | **chose** | chosen | *We **chose** the second option.* |
| give | **gave** | given | *She **gave** her password to the caller.* |
| come | **came** | come | *The alert **came** at 2:15.* |
| become | **became** | become | *It **became** clear that...* |

### Remember: three "trap" verbs

1. ***read*** looks the same in the past, but sounds different: *I read (reed) every day. Yesterday I read (red) the report.*
2. ***put, set, shut, spread, cut, hit, let*** don't change at all.
3. ***pay → paid***, ***say → said***: not ~~*payed*~~, ~~*sayed*~~.

### How to learn them

- **Five a day.** Say the three forms aloud: *steal, stole, stolen. Send, sent, sent.*
- **Use them in a sentence about security.** The sentence is what your memory keeps.
- **Groups with the same pattern** are easier: *send-sent, spend-spent, lend-lent*; *buy-bought, bring-brought, think-thought, catch-caught, teach-taught*; *know-knew, throw-threw, grow-grew*.

---

## Part 4: Negatives and questions

You learned this in Week 2. In the past: ***did*** for all subjects, and the **basic** verb.

| | Positive | Negative | Question |
|---|---|---|---|
| regular | *She **clicked** the link.* | *She **didn't click** the link.* | ***Did** she **click** the link?* |
| irregular | *They **stole** the data.* | *They **didn't steal** the data.* | ***Did** they **steal** the data?* |

**After *did / didn't*, always the basic verb.** Even for irregular verbs.
❌ *He didn't **sent** it.* ❌ *Did they **stole** it?* ❌ *I didn't **went**.*
✅ *He didn't **send** it.* ✅ *Did they **steal** it?* ✅ *I didn't **go**.*

### *was* and *were*

***Be*** is the only verb with **two** past forms:

| *I, he, she, it* | *you, we, they* |
|---|---|
| ***was*** | ***were*** |
| *The server **was** down.* | *The servers **were** down.* |
| *I **wasn't** at work.* | *We **weren't** at work.* |
| ***Was** it a false positive?* | ***Were** they online?* |

**Never** use *did* with *was/were*: ❌ *Did the server was down?* ✅ ***Was** the server down?*

***There was / There were:*** *There **was** a problem with the VPN. There **were** 400 failed logins.*

---

## Part 5: Telling a short incident story

When you tell what happened, in a ticket, an email or a meeting, keep it **in order**, and keep it **factual**.

Here is the invoice story, told correctly:

> *Last year, an attacker **stole** the password of an accountant at one of our suppliers. For three weeks, he secretly **read** the accountant's emails. When our monthly invoice **was** due, he **sent** an email from the supplier's real email account to our Finance team. The email **said** that the supplier's bank details **had changed**[^1]. Sarah in Finance **believed** it, and she **paid** the invoice, £18,000, to the new account. Two weeks later, the real supplier **called** and **asked** about the missing payment. Only then **did** we **understand** what **happened**. We **lost** the money: the bank **couldn't** get it back.*

[^1]: ***had changed*** is the **past perfect**: something that happened **before** another past event. You'll meet it later in the course. For now, notice it.

Notice:
- **Time words** start many sentences: *Last year, For three weeks, When..., Two weeks later, Only then.*
- **One event, one sentence** (mostly).
- **Facts**, not blame: *Sarah believed it*, not *Sarah was stupid*.

---

## Part 6: Common mistakes

| Mistake | ❌ | ✅ |
|---|---|---|
| Present instead of past | *Yesterday I **check** the logs.* | *Yesterday I **checked** the logs.* |
| *-ed* on irregular verbs | *He **sended** / **stealed** / **payed**.* | *He **sent** / **stole** / **paid**.* |
| Past verb after *did* | *Did you **checked**? I didn't **saw**.* | *Did you **check**? I didn't **see**.* |
| *did* with *was* | *Did it was a phishing email?* | ***Was** it a phishing email?* |
| *before* for *ago* | *before two days* | *two days **ago*** |
| *the last week* | *I saw it **the last week**.* | *I saw it **last week**.* |
| Extra syllable on *-ed* | *block-ed, click-ed* | *blokt, clikt* |
| Mixing tenses in a story | *He sent an email and Sarah **pays** it.* | *He sent an email and Sarah **paid** it.* |

---

## Summary (read twice)

- **Past simple:** finished actions at a time in the past: *yesterday, last week, two days **ago**, in 2025, at 14:05*.
- **Regular:** *-ed* for every subject. Spelling: *deleted, tried, deployed, stopped, logged*.
- **Say -ed:** /t/ *clicked*, /d/ *logged*, /ɪd/ only after *t/d*: *deleted, added*.
- **Irregular:** learn the 40: *was/were, had, did, got, went, made, took, sent, found, knew, stole, broke, lost, paid, bought, sold, hid, spread, left, began, ran, put, set, shut, caught, said, told, spoke, wrote, read, thought, understood, saw, heard, felt, forgot, chose, gave, came, became*.
- **Negatives and questions:** *didn't / Did* + **basic verb**. *was/were* for *be* (no *did*).
- **Stories:** in order, time words at the start, one event per sentence, facts not blame.

---

## Checklist: tick when done

- [ ] Wrote ten past time phrases, and five sentences with *ago*.
- [ ] Wrote the spelling table with two new examples per row.
- [ ] Said 15 regular past verbs aloud, and sorted them into /t/, /d/, /ɪd/.
- [ ] Learned Group 1 of the irregular verbs (all three forms, aloud).
- [ ] Wrote one security sentence for each verb in Group 2.
- [ ] Told the invoice story aloud, from memory, in the past simple.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Irregular verbs in Anki.** Make a card for each irregular verb: front *steal*, back *stole, stolen + "They stole the password."* Review them daily for two weeks. After that, you'll never write *stealed* again. (Start with Group 1 and Group 2: they're the ones that appear in every incident report.)

## Study tip

**Read incident write-ups.** Many companies publish **post-incident reports** (sometimes called "post-mortems") after outages and attacks. They're written mostly in the past simple. Search for one from a big tech company (for example, an outage report). Read it, and underline every past verb. Circle the irregular ones.

---

## Revision questions

1. Write the past simple: (a) *click* (b) *delete* (c) *try* (d) *stop* (e) *deploy* (f) *log* (g) *copy* (h) *encrypt*
2. /t/, /d/ or /ɪd/? (a) *blocked* (b) *uploaded* (c) *allowed* (d) *pushed* (e) *started* (f) *logged*
3. Write the past simple: (a) *steal* (b) *send* (c) *pay* (d) *find* (e) *take* (f) *buy* (g) *catch* (h) *say* (i) *think* (j) *read*
4. Correct the mistakes: (a) *The attacker sended an email.* (b) *Did you checked the logs?* (c) *The worm spreaded fast.* (d) *Did the server was offline?*
5. Rewrite with *ago*: (a) *The attack started before three hours.* (b) *I joined Northstar before four weeks.*
6. Make the sentence negative, then a question: *The user gave his password to the caller.*
7. Put the story in the past simple: *An attacker **buys** a domain that **looks** like ours. He **sends** emails to our staff. Two people **click** the link. One person **types** her password. The SOC **finds** the problem the same day.*

## Homework

1. **Tell an incident story.** Find a short news story about a real cyber attack (a data breach, a ransomware attack). Write **6 to 8 sentences** about **what happened**, in the past simple, in order. Use at least **five** irregular verbs.
2. **Say it.** Tell the story aloud, from your notes, and record it. Listen for your *-ed* endings: did you add extra syllables?
3. **Irregular verb cards.** Make cards (paper or Anki) for all 40 verbs. Review Group 1 and 2 every day this week.

---

## Connections: how today links to everything else

- **Week 2:** *did / didn't* in questions and negatives. Now you use them for real stories.
- **Week 3:** the present simple for how a system **works**. Today: the past simple for what **happened** to it.
- **Week 5:** the **past participle** (the third column) makes the present perfect: *The password **has been stolen**. We **have found** the malware.*
- **Week 17:** in a security report, the "What happened" section is written in the past simple.
- **Week 22:** post-incident reviews: the past simple, plus *should have* and *would have*.
- **Tomorrow:** the past continuous, and building a timeline.

## End of English, Chapter 16

Bilal told the story again. Slowly this time. *Stole. Read. Sent. Said. Paid.* He stopped once, at *understood*, and got it right.

When he finished, Marta nodded. "Good. Now the last question. What did we change after this?"

"I don't know," said Bilal. "The report doesn't say."

"It does. Page 14. Read it."

He found it. *Lessons learned and actions taken.* He read it aloud: "*After the incident, Finance introduced a new rule. If a supplier asks to change their bank details, Finance calls the supplier on a known phone number, not the number in the email, before they make any payment.*"

"One phone call," said Marta. "That's all. One phone call would have saved eighteen thousand pounds." She closed the folder. "That's what this job is, Bilal. Not just catching attackers. Finding the one phone call. The one small rule. And writing it so clearly that people actually follow it."

She stood up, then stopped at the door.

"Who was the Sarah in Finance? Do you want to know?"

Bilal nodded.

"Same Sarah who has laptop FIN-LT-042. The one with fifteen connections to a strange website last week." Marta's face didn't change. "She was very upset after the invoice. She thought she would lose her job. She didn't. Priya made sure of that. Remember that, when you write about people in an incident. Everybody in a timeline is a real person."

---

## A word for you before you sleep

The past simple is the tense of stories, and every incident is a story: something happened, then something else, then we found it, then we fixed it. Today you learned how to tell those stories correctly, with the forty irregular verbs that attackers seem to love: *stole, sent, broke, hid, spread*. Learn five a day. And remember Marta's last words: every name in a timeline belongs to a real person. Tomorrow: the timeline itself.

---

## Notes (hard words explained)

- **[N1] Business email compromise (BEC):** an attack where a criminal gets into (or fakes) a real business email account, and uses it to trick people into paying money or sending data. One of the most expensive types of cybercrime.
- **[N2] Past simple:** the basic past tense: *clicked, sent, was*. Used for finished actions at a time in the past.
- **[N3] Irregular:** not following the normal rule. *Regular* verbs add *-ed*; *irregular* verbs change in other ways: *go → went*.
