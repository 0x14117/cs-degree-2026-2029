# English Week 20, Day 2: Explaining Tech to Non-Technical People, and Handling Questions

**Type:** Lecture (with speaking practice)
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, your phone (to record yourself), a timer, and one person who doesn't work in IT (a friend, a relative, a flatmate) for ten minutes at the end

---

## Yesterday, today, tomorrow

- **Yesterday:** **presentations**: two questions first (audience and action), a key message, a structure you can hear, signposting, slides with headline titles and few words, delivery at 130 to 150 words a minute, and managing nerves. Bilal turned twenty-three slides into five.
- **Today:** **explaining technical things to people who aren't technical**: the curse of knowledge, jargon, analogies (and where they break), the *so what?*, numbers that mean something, explaining in layers, and **handling questions**, including the difficult ones.
- **Tomorrow:** the workshop: you'll plan, rehearse and record a **five-minute talk on phishing**, and answer questions on it.

## Our story: The Graham test (English, Chapter 97)

On Monday, Bilal rehearsed his talk for the first time in front of a real person. He chose Graham from Finance, because the talk was for people like Graham, and because Graham had once said that nobody reads the blue folder.

They sat in the small meeting room at lunchtime. Graham had a sandwich. Bilal had five slides and a card.

The first minute went well: the story about his mother, the real phishing email on the screen. Graham stopped eating. Then Bilal reached the second slide, with the three warning signs circled, and he began to explain.

"So the first sign is the sender. The display name says *Northstar Accounts*, but if you look at the actual address, it's a lookalike domain. They've registered *n0rthstar* with a zero, and because there's no DMARC enforcement on their side, it passes SPF, so our gateway doesn't flag it. And the link goes to a credential harvesting page, behind a URL shortener, so—"

Graham had put his sandwich down. His face had the polite, careful expression of a man who is lost and doesn't want to say so.

Bilal stopped. "You're lost."

"I understood *the*," said Graham, "and *Northstar*." He smiled apologetically. "What's a domain?"

Bilal opened his mouth to explain what a domain was, and realised that he was about to use three more words that Graham wouldn't know. He closed it again.

"OK," he said slowly. "You know when you get a letter? There's a name on the envelope, the person it's **from**. Anyone can write any name there. I could send you a letter and write *The King* on the back. It doesn't make it from the King."

Graham nodded.

"The name you see in your inbox is like that. It's just a name someone typed. But the real address, the bit after the *@* sign, is harder to fake. So: check the bit after the *@*. If it's not exactly *northstar.co.uk*, it's not from us."

"Oh," said Graham. "Oh, that's simple."

"It is simple," said Bilal, surprised. "I made it complicated."

Graham picked up his sandwich again. Then he put it down. "Can I ask something? What if it **is** from the real address? What if someone's got into my boss's actual email?"

It was a very good question. Bilal felt the old panic for a second: *I should know everything.* Then he remembered what Marta had said, months ago: *Saying "I don't know" is not a weakness. Guessing is.*

"Honestly? Then the address won't help you," he said. "That's why the most important sign isn't the address. It's the **hurry**. *Pay this today. Your account will close in one hour.* If an email makes you hurry, stop and check, even if it's from your boss. **Especially** if it's from your boss."

Graham was quiet for a moment. "So the address is the clue," he said. "But the hurry is the alarm."

Bilal wrote it down.

> **Big question for you:** Bilal understood phishing better than Graham did, and that was exactly what made his first explanation fail. Why is it so hard to remember what it was like **not** to know something? When you were learning English, which explanations helped you most, and why?

---

## Today's goals

By the end of today, you will be able to:

1. Recognise the **curse of knowledge** in your own explanations.
2. Decide whether to **replace, explain or keep** a technical word, and define it in plain English.
3. Use **analogies** to explain technical ideas, and say where an analogy **stops working**.
4. Move from **what** something is to **so what** it means for the listener.
5. Present **numbers** so that non-technical people understand and remember them.
6. Explain the same idea in **layers**: one sentence, one paragraph, the detail.
7. **Handle questions**: listen, rephrase, answer briefly, check; and deal with difficult questions calmly.

---

## Part 1: The curse of knowledge

Once you know something, it's very hard to imagine **not** knowing it. Psychologists call this the **curse of knowledge**. It's why experts are often bad at explaining their own subject: they skip steps that seem obvious to them, and use words they've forgotten are technical.

In security, it's a serious problem. If staff don't understand you, they don't change what they do, and the attacker wins.

### Signs you've been cursed

- You use more than one technical word in a sentence.
- You start with **how** it works, not **why** it matters to them.
- You say *basically*, *simply* or *just* before something that isn't basic, simple or just.
- The listener nods a lot but asks no questions (Week 19: the nod).
- The listener's first question is *What's a...?*

### The cure

- **Picture one real person** from the audience (Bilal pictured Graham) and explain it to **them**.
- **Test it** on someone outside IT before the real talk.
- **Watch their face.** If they look lost, stop and check: *Does that make sense? / Am I going too fast?* (And mean it: wait for the answer.)

---

## Part 2: Jargon: replace, explain or keep

**Jargon** is the technical vocabulary of a group. It's useful **inside** the group (it's quick and precise) and confusing **outside** it.

For each technical word, choose one of three options:

| Option | When | Example |
|---|---|---|
| **Replace** it with plain words | the audience doesn't need the word itself | *credential harvesting page* → *a fake login page that steals your password* |
| **Explain** it once, then use it | the audience will need the word again (in emails, warnings, the news) | *Phishing, that's an email pretending to be someone you trust, ...* |
| **Keep** it | the audience already knows it | *password*, *email*, *link*, *attachment* (for most office staff) |

### Common security jargon, in plain English

| Jargon | Plain English |
|---|---|
| **Phishing** | an email or message that pretends to be from someone you trust, to trick you |
| **Malware** | harmful software |
| **Ransomware** | harmful software that locks your files and demands money to unlock them |
| **Credentials** | your username and password |
| **MFA / two-factor** | a second check when you log in, such as a code on your phone |
| **Spoofed sender** | a fake *from* name or address |
| **Domain** | the part of an email or web address after the *@* or *www.* (*northstar.co.uk*) |
| **Patch / update** | a fix from the software maker that closes a weakness |
| **Vulnerability** | a weakness that an attacker could use |
| **Exploit** | (verb) to use a weakness to attack; (noun) the method or code that does it |
| **Endpoint** | a laptop, phone or computer that people use |
| **Incident** | something that went wrong (or may have), which needs investigating |

### Ways to explain a word in a sentence

- *X, which means..., ...* → *MFA, which means a second check when you log in, ...*
- *X, that's..., ...* (spoken) → *Ransomware, that's software that locks your files, ...*
- *... (what we call X)* → *... a fake login page, what we call credential harvesting.*
- *In other words, ...* → *The domain isn't on our allow-list. In other words, we've never seen it before.*

> **Warning:** don't over-correct. Explaining *email* to an office worker is patronising. Know your audience (yesterday's first question).

---

## Part 3: Analogies

An **analogy** explains something unfamiliar by comparing it to something familiar. A good analogy can do in one sentence what a diagram does in eleven boxes.

### Useful patterns

| Pattern | Example |
|---|---|
| *It's a bit like...* | *A firewall is a bit like a security guard at the door of a building.* |
| *Think of it as...* | *Think of MFA as a second lock on your front door.* |
| *Imagine...* | *Imagine you got a letter with "The King" written on the back.* |
| *It's the same idea as...* | *It's the same idea as checking someone's ID before you let them in.* |
| *X is to Y what A is to B.* (formal) | *A patch is to software what a repair is to a broken window.* |
| *If..., would you...?* (second conditional) | *If a stranger rang and said they were from your bank, would you tell them your PIN?* |

### Good security analogies

| Idea | Analogy |
|---|---|
| Spoofed sender | Anyone can write any name on the back of an envelope. |
| MFA | A second lock: a thief who steals one key still can't get in. |
| Patching | Repairing a broken window before someone climbs through it. |
| Backups | A photocopy of important papers, kept in a different building. |
| Phishing | A con artist on the phone, but by email; they don't break in, they ask you to open the door. |
| Encryption | Writing a letter in a code that only you and the receiver can read. |
| Least privilege | Giving the cleaner a key to the office, not to the safe. |

### Where analogies break

Every analogy is wrong somewhere. A good speaker **says where**, if it matters:

> *MFA is like a second lock. **The difference is that** a thief can sometimes trick you into opening the second lock for them, by asking you for the code. So never give your code to anyone.*

Useful phrases: *The difference is that... / Where the analogy breaks down is... / Of course, it's not exactly the same: ...*

### Choosing an analogy

- **From the audience's world**, not yours. For Finance: invoices, signatures, approvals. For HR: references, ID checks. For a twelve-year-old in Mardan: a fake message to her mother.
- **Simple**: if the analogy needs explaining, it isn't helping.
- **One** good analogy is better than three. Mixing them confuses people.

---

## Part 4: The *so what?*

Technical people explain **what** and **how**. Non-technical people need **so what?**: what this means for **them**.

Climb the ladder:

| Level | Example |
|---|---|
| **What it is** (feature) | *We've added a Report button to Outlook.* |
| **What it does** (effect) | *It sends the email to the security team and removes it from your inbox.* |
| **So what?** (for **you**) | *So if you're not sure, you don't have to decide. One click, and it's our problem, not yours.* |

### *So what?* language

- *What this means for you is...*
- *In practice, this means...*
- *The reason this matters is...*
- *Why should you care? Because...*
- *So the next time..., you can...*

> **Test:** after every technical sentence, ask yourself, silently, *so what?* If you can't answer it **for this audience**, either answer it out loud or cut the sentence.

---

## Part 5: Numbers that mean something

Non-technical audiences (and boards: Week 17) remember numbers that are **round**, **compared** and **human**.

| ❌ Hard to remember | ✅ Easy to remember | Technique |
|---|---|---|
| *We received 1,847 phishing emails in Q2.* | *We received about 20 phishing emails every working day last quarter.* | **Round** it and use a **familiar unit** |
| *The click rate was 4.7%.* | *About one person in twenty clicked.* | **Natural frequencies** (*1 in 20*) |
| *60 recipients.* | *It reached 60 of us: about one in four people in this building.* | Make it **human** and **local** |
| *Reports rose from 37 to 81.* | *Reports more than doubled.* | **Compare** |
| *A ransomware incident costs an average of £X.* | *That's more than this office spends on coffee in ten years.* | **Compare** with something known (but check it's true!) |

**Precision still matters** for decisions (the board needs £3,800, not *about four thousand*). For a general audience, round **honestly**: *about*, *nearly*, *just over*, *more than*. Never round in a way that changes the meaning (Week 17).

---

## Part 6: Explaining in layers

Prepare **three** layers for every important idea. Start with the top layer, and go deeper only if the audience needs it.

| Layer | Length | Example: *What is MFA?* |
|---|---|---|
| **1. The headline** | one sentence | *It's a second check when you log in, usually a code on your phone.* |
| **2. The explanation** | three or four sentences | *Passwords get stolen all the time. With MFA, a stolen password isn't enough, because the attacker doesn't have your phone. It blocks most account takeovers. It takes about five seconds a day.* |
| **3. The detail** | as long as needed | Authenticator apps vs SMS; push fatigue; phishing-resistant MFA; passkeys... |

In a five-minute talk, use **layers 1 and 2**. Keep layer 3 for questions (Bilal's eighteen slides *For questions afterwards*). In an interview (Week 21), offer layer 1 and ask: *Would you like me to go into more detail?*

---

## Part 7: Handling questions

Questions are where you show you really understand your subject. They're also where many speakers panic. A simple process helps.

### The process: LRAC

1. **Listen** to the whole question. Don't start answering in your head after five words. If it's long, note the key words.
2. **Rephrase** it, briefly, for the room (essential when half the audience is on video and can't hear the person who asked): *So the question is: what if the email comes from your boss's real account?* This also checks you've understood, and gives you three seconds to think.
3. **Answer** briefly: **BLUF** first, then one reason or example. Thirty seconds is usually enough.
4. **Check**: *Does that answer your question?* (Look at the person who asked.)

### Useful phrases

| Situation | Phrases |
|---|---|
| **Inviting questions** | *I'm happy to take any questions. / Does anyone have any questions? / Any questions from those of you on video?* |
| **Welcoming a question** | *Good question. / Thanks, that's an important point. / I'm glad you asked that.* (Use these **sometimes**, not before every answer, or they sound automatic.) |
| **Clarifying** | *Sorry, could you say a bit more about what you mean by...? / Do you mean... or...?* |
| **You don't know** | *That's a good question, and I don't know the answer. I'll find out and email you this afternoon.* / *I'm not sure. Kev, do you know?* |
| **Off-topic** | *That's a bit outside what I'm covering today, but I'd be happy to talk about it afterwards.* |
| **A comment, not a question** | *Thanks, that's a really useful point.* (No answer needed.) / *Thanks. Would anyone like to add anything to that?* |
| **Several questions at once** | *There are two questions there. Let me take the first one first...* |
| **A hostile or critical question** | *I can understand why you'd feel that way.* / *That's a fair challenge.* Then answer the **content** calmly, without getting defensive. |
| **Running out of time** | *We've got time for one more question. / I'm afraid we're out of time, but I'll stay for a few minutes, and you can email me.* |

### Difficult questions

- **"I don't know" is a complete answer**, if you add when you'll find out. Never guess about security: a confident wrong answer can cause real harm (Marta: *Saying "I don't know" is not a weakness. Guessing is.*).
- **A hostile question** usually comes from a real worry or a bad experience. Find it: *It sounds like the security warnings have caused problems for your team. Can you tell me more?* Disagree with the idea, not the person (Week 19).
- **A question that attacks your premise** (*Isn't this all a waste of time? We've never been hacked.*): acknowledge, then evidence: *I hope that's true. We did, though, receive about twenty phishing emails a day last quarter, and last month one reached sixty of us. So far, people have spotted them, and I'd like to keep it that way.*
- **Silence** after *Any questions?*: wait **five seconds**. It feels long. Then, if nobody asks: *One question I often get is...*, and answer it. That usually starts others.

---

## Summary (read twice)

- **Curse of knowledge:** experts skip steps and forget which words are technical. Picture one real person; test on someone outside IT; watch faces.
- **Jargon:** **replace**, **explain once**, or **keep**. *X, which means... / In other words, ...* Don't patronise.
- **Analogies:** *It's a bit like... / Think of it as... / Imagine...* From **their** world; simple; one at a time; say where it **breaks**: *The difference is that...*
- **So what?** Feature → effect → what it means for **you**. *In practice, this means...*
- **Numbers:** round honestly, *1 in 20*, compare, make it human and local.
- **Layers:** headline (1 sentence) → explanation (3–4) → detail (for questions).
- **Questions:** **L**isten → **R**ephrase for the room → **A**nswer briefly (BLUF) → **C**heck. *I don't know, but I'll find out by...* Never guess. Hostile questions: find the worry; stay calm. Silence: wait five seconds.

---

## Checklist: tick when done

- [ ] Found three jargon words in something I've written, and chose replace / explain / keep for each.
- [ ] Wrote and said aloud two analogies, each with *The difference is that...*
- [ ] Climbed the *so what?* ladder for one security control.
- [ ] Rewrote three numbers to be round, compared or human.
- [ ] Prepared three layers for one technical idea.
- [ ] Practised LRAC with three questions, out loud.
- [ ] Explained one technical idea to someone outside IT, and asked what they understood.

## Skill tip

**Ask them to explain it back.** After you explain something important, don't ask *Does that make sense?* (everyone says *yes*). Ask *Just so I know I've explained it well, how would you explain it to someone in your team?* It sounds like it's about **your** explanation, not their understanding, so nobody feels tested. And you'll find out exactly what they understood. That's what Graham did without being asked: *So the address is the clue. But the hurry is the alarm.*

## Study tip

**Collect analogies.** Keep a page in your notebook for analogies that work. When you hear a good one (in a lecture, a podcast, from a colleague, from your grandmother), write it down with the idea it explains. Test your own on non-technical friends and keep the ones that make people say *Oh, I see!* In a year, you'll have a page of explanations that took other people years to find.

---

## Revision questions

1. What is the **curse of knowledge**? Give two signs of it in a speaker.
2. For each word, write **replace**, **explain** or **keep** for an audience of new Finance staff, and write the plain English: (a) *credential harvesting* (b) *phishing* (c) *email attachment* (d) *lateral movement*.
3. Write an analogy for each, using a different pattern: (a) backups (b) a patch (c) least privilege.
4. Complete with where the analogy breaks: *A firewall is like a security guard at the door. The difference is that...*
5. Climb the *so what?* ladder for: *All laptops now have full-disk encryption.*
6. Make these numbers easier to remember: (a) *8.3% of staff clicked.* (b) *We blocked 12,412 malicious emails in 2026.* (c) *Phishing reports went from 41 to 126.*
7. Someone asks: *"Why do I have to do MFA every day? It's so annoying."* Answer using LRAC.

## Homework

1. **The Graham test.** Explain one technical thing from your work or studies to someone outside IT, in under one minute. Then ask them to explain it back. What did they get wrong? Change your explanation and try again.
2. **Jargon audit.** Take a page you've written this year (an email, a report, an essay). Highlight every technical word. For each one, decide: replace, explain or keep, for a non-technical reader. Rewrite the page.
3. **Ten questions.** Write ten questions that someone in a non-technical audience might ask after a talk on phishing, including two difficult ones. Answer each in 30 seconds, aloud. Record the two difficult ones.

---

## Connections: how today links to everything else

- **Week 12:** BLUF: answer first, in replies to questions too.
- **Week 13:** writing for different readers.
- **Week 15:** summarising and the Graham test (the one-page procedures).
- **Week 17:** the board: numbers that mean something; the *so what?* of every finding.
- **Week 19:** checking understanding, disagreeing without attacking.
- **Yesterday:** structure, slides, delivery and nerves.
- **Tomorrow:** the workshop: your five-minute talk on phishing.
- **Week 21:** interviews: *Explain X to me as if I'm not technical* is one of the most common questions.

## End of English, Chapter 97

They finished at ten to two. Graham had asked four more questions, and Bilal had answered three of them. The fourth (*Does the Report button work on my phone?*) he didn't know.

"I'll find out and tell you this afternoon," he said, and wrote it on his card.

It didn't, it turned out. Not on the phone app. He emailed Graham at three, and then he emailed Owen, and by Thursday it did.

That evening, he rewrote slide 2. The headline used to say *Three warning signs*. Now it said:

> ***The address is the clue. The hurry is the alarm.***

Underneath, in small letters he'd almost certainly be told to remove, he added: *(Thanks, Graham.)*

He didn't remove it. Some things you leave on a slide on purpose.

---

## A word for you before you sleep

Today you learned the hardest skill in security: making people who don't care about technology understand it well enough to act. You learned to notice the curse of knowledge, to choose what to do with jargon, to find analogies from your listener's world and say where they break, to answer *so what?*, to turn numbers into something human, and to take questions calmly, including the ones you can't answer. In the story, Bilal's best line came from Graham, not from him. That happens when you really listen. Tomorrow: your own five-minute talk.

---

## Notes (hard words explained)

- **Curse of knowledge:** the difficulty experts have in imagining what it's like not to know something.
- **Jargon:** technical words used by a particular group, which outsiders may not understand.
- **Patronising:** treating someone as if they're less intelligent than they are.
- **Analogy:** a comparison between two things, used to explain one of them.
- **Con artist:** a person who tricks people, often to get their money.
- **Natural frequency:** a number expressed as *X in Y* (*1 in 20*), which most people find easier than a percentage.
- **Premise:** an idea that an argument or a question is based on.
- **Display name:** the name shown in an email client, which the sender can choose freely.
- **Lookalike domain:** a web or email address made to look like a real one (*n0rthstar* with a zero).
- **DMARC, SPF:** email authentication standards that help receiving servers detect forged senders (you'll meet them in your networking modules; Graham doesn't need them).
- **Allow-list:** a list of things (addresses, programs) that are allowed; everything else is blocked or checked.
