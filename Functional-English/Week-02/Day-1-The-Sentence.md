# English Week 2, Day 1: The Sentence

**Type:** Lecture
**Time:** about 1 hour
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Last week:** how to learn English as an adult; words, the dictionary and word stress; your introduction, written and recorded. Priya's rule: *start every message with **one** sentence that tells the most important thing.*
- **Today:** **the sentence**. What a sentence needs. English word order. Capital letters and full stops. Two common problems: **fragments** and **run-on sentences**.
- **Tomorrow:** questions and negatives: how to ask clearly, and how to say *no*.

## Our story: Checked. Bad. Blocked. (English, Chapter 6)

Bilal's second week was different. Now he came to Northstar only on Mondays and Thursdays, and on the other days he had lectures. On Monday morning, his queue had 23 alerts.

He worked fast. He was good at this part. He checked the IP addresses, he looked at the logs, he found the false positives. For each alert, he had to write a short **note**[N1] in the ticket, so that other analysts could see what he did.

By lunchtime, he had closed 15 tickets. He felt good.

At 2 p.m., Marta sat down next to him with her coffee and opened one of his tickets. She read the note aloud.

> *checked ip. bad. on abuse list. blocked. user not clicked. closed*

Then she opened another one.

> *the alert was for the login from the new country and I checked the user and it was the user he is on holiday in Spain and his manager said ok it is fine also the MFA was used so I think it is not the attacker and I closed it*

She put her coffee down.

"Bilal," she said. "Your work is good. You found the right answers. But imagine it's 3 a.m., and I'm on the night shift, and this IP comes back. I open your ticket. What do I learn?"

Bilal looked at the first note. *checked ip. bad.* What IP? Bad how? *blocked.* Blocked where? By who?

Then he looked at the second note. It was one sentence. Sixty-five words. No full stops.

"The first one is too short," he said slowly. "And the second one is too long."

"Yes. The first is **pieces** of sentences. The second is **five** sentences pretending to be one." She took out the red pen, but she didn't use it. "Today I'll show you the most important thing in English writing. More important than any long word."

"What is it?"

"The sentence."

> **Big question for you:** Bilal's notes were for someone he might never meet: an analyst at 3 a.m., months from now. When you write for a stranger in the future, who are you really writing for? And how is writing a clear note like writing clean code?

---

## Today's goals

By the end of today, you will be able to:

1. Say what a **sentence** needs: a **subject** and a **verb**, and a complete idea.
2. Put words in the right **English word order**: subject, verb, object, place, time.
3. Use **capital letters** and **full stops** correctly.
4. Find and fix **fragments** (pieces of sentences).
5. Find and fix **run-on sentences** (too many ideas without full stops).

---

## Part 1: What is a sentence?

A **sentence**[N2] is a group of words that gives **one complete idea**. In English, every complete sentence needs **two things**:

1. a **subject**[N3]: **who** or **what** the sentence is about;
2. a **verb**: what the subject **does** or **is**.

| Subject | Verb | (the rest) |
|---|---|---|
| *The firewall* | *blocked* | *the IP address.* |
| *I* | *checked* | *the logs.* |
| *The user* | *is* | *on holiday.* |
| *Kev* | *laughed.* | |

The last example, *Kev laughed.*, has only two words. It is still a complete sentence: it has a subject and a verb, and the idea is complete.

### The subject can be long

Sometimes the subject is more than one word. Find the **main noun**:

- *The new **analyst** from Pakistan* | *closed* | *fifteen tickets.*
- ***All** the failed logins from that IP* | *happened* | *in two minutes.*

### English needs a subject, always

In Urdu and Pashto, you can often leave out the subject: the verb tells you who. In English, you **can't**. The subject must be there, even if it's just *it* or *there*.

| ❌ No subject | ✅ With a subject |
|---|---|
| *Is raining.* | ***It** is raining.* |
| *Is a problem with the server.* | ***There** is a problem with the server.* |
| *Checked the logs.* | ***I** checked the logs.* |
| *Is very important to patch.* | ***It** is very important to patch.* |

> 💭 **Pause and think:** In Python, `print()` needs brackets, even if they're empty. In Java, every statement ends with `;`. English has rules like this too: every sentence needs a subject, even an "empty" one like *it* or *there*. Why do you think English is so strict about this?

---

## Part 2: English word order

English word order is **fixed**. The meaning comes from the **order** of the words.

> *The attacker scanned the server.* (the attacker did it)
> *The server scanned the attacker.* (now the server did it!)

### The basic order: S, V, O

| **S**ubject | **V**erb | **O**bject[N4] |
|---|---|---|
| *The analyst* | *blocked* | *the IP.* |
| *The script* | *deletes* | *old files.* |
| *Users* | *reuse* | *passwords.* |

**Urdu and Pashto order is different.** In Urdu, the verb usually goes at the **end**: *main ne server restart kiya* (I server restarted). If you translate word by word, you'll get the wrong English order.

| ❌ Translated order | ✅ English order |
|---|---|
| *I the server restarted.* | *I restarted the server.* |
| *The attacker the password stole.* | *The attacker stole the password.* |

**The rule:** in English, the **verb comes straight after the subject**, and the object comes **after** the verb.

### Adding place and time

When you add **where** and **when**, they usually go at the **end**, in this order: **place**, then **time**.

| Subject | Verb | Object | **Place** | **Time** |
|---|---|---|---|---|
| *I* | *checked* | *the logs* | *on the web server* | *this morning.* |
| *We* | *patch* | *our laptops* | *in the office* | *every Tuesday.* |
| *The attack* | *started* | | *in the US* | *at 3 a.m.* |

You can also put the **time** at the **start**, for emphasis[N5]: *This morning, I checked the logs on the web server.* (Note the comma.)

### Where does "always", "often", "never" go?

Words that say **how often** usually go **before** the main verb, but **after** *is/are/was*:

- *I **always** check the IP.* (before *check*)
- *The server **often** crashes.*
- *The server **is often** slow.* (after *is*)
- *Kev **never** talks slowly.*

---

## Part 3: Sentences with *be*

Many sentences use the verb ***be*** (*am, is, are, was, were*). After *be*, you can have:

| Subject | be | What comes after |
|---|---|---|
| *The password* | *is* | ***weak.*** (adjective) |
| *Marta* | *is* | ***a senior analyst.*** (noun) |
| *The logs* | *are* | ***on the server.*** (place) |
| *The alert* | *was* | ***a false positive.*** (noun) |

**Two common mistakes:**

1. **Leaving out *be*.** ❌ *The password weak.* → ✅ *The password **is** weak.*
2. **Using *be* with another verb.** ❌ *I am agree.* ❌ *He is work here.* → ✅ *I agree.* ✅ *He works here.* (*Agree* and *work* are already verbs. They don't need *am* or *is*.)

---

## Part 4: Capital letters and full stops

### Full stops

Every sentence ends with a **full stop** (.), a **question mark** (?) or an **exclamation mark** (!). In professional writing, use **!** very rarely, and never **!!!**.

### Capital letters

Use a capital letter for:

| Rule | Examples |
|---|---|
| The **first word** of a sentence | ***The** server is down.* |
| The word **I** (always) | *Yesterday **I** checked it.* |
| **Names** of people | *Marta, Kev, Bilal* |
| **Places** | *Liverpool, Pakistan, Mardan, Europe* |
| **Companies and products** | *Microsoft, Google, Northstar, Windows, Linux, Wireshark* |
| **Languages and nationalities** | *English, Urdu, Python, Java, Pakistani* |
| **Days and months** | *Monday, December* (but **not** seasons: *winter, spring*) |
| **Titles** of reports, modules, documents | *Introduction to Programming* |
| **Acronyms**[N6] (usually all capitals) | *IP, DNS, MFA, SOC, CVE, URL* |

Do **not** use capitals for ordinary words in the middle of a sentence. ❌ *The **Server** has a **Vulnerability**.* → ✅ *The server has a vulnerability.*

And don't write whole sentences in CAPITALS. In emails and chat, **capitals look like shouting**.

### Tech names: be careful

Some tech names have their own special capitals. Write them **exactly** as the company does. This shows care, and in security, care matters.

| ✅ Correct | ❌ Common mistakes |
|---|---|
| *GitHub* | *Github, github* |
| *JavaScript* | *Javascript, javascript* |
| *macOS, iPhone* | *MacOS, Iphone* |
| *PowerShell* | *Powershell* |
| *Wi-Fi* | *wifi, WIFI* |
| *Nmap* (or *nmap* as a command) | *NMAP* |
| *LinkedIn* | *Linkedin* |

---

## Part 5: Fragments

A **fragment**[N7] is a piece of a sentence. It has no subject, or no verb, or the idea is not complete.

| Fragment | What's missing | Full sentence |
|---|---|---|
| *Checked the IP.* | subject | *I checked the IP.* |
| *Bad.* | subject and verb | *The IP is on an abuse list.* |
| *Because the user was on holiday.* | the main idea | *The login was safe, because the user was on holiday.* |
| *The new firewall rule.* | verb | *The new firewall rule blocks port 23.* |
| *For example, phishing.* | subject and verb | *Some attacks use email, for example, phishing.* |

**Watch out for *because*.** A sentence that **starts** with *because* is a fragment, unless it has a second part. ❌ *Because the patch failed.* ✅ *The server crashed because the patch failed.* ✅ *Because the patch failed, the server crashed.*

### Are short notes always wrong?

Not always. In some places, short notes are normal: a to-do list, a commit message, a slide, a quick chat message to a friend. For example: *Fixed typo in README.*

But in **tickets**, **reports**, **emails** and anything someone will read **later**, without you there to explain, use **full sentences**. The reader can't ask you what you meant.

---

## Part 6: Run-on sentences

A **run-on sentence** is the opposite problem: many ideas, joined with no full stops, or only with commas or *and... and... and...*

> ❌ *The alert was for a login from a new country and I checked the user and he is on holiday in Spain and his manager said ok, also MFA was used so I think it is not an attacker and I closed it.*

This is hard to read because the reader has to find where each idea starts and stops. Let's cut it into **one idea per sentence**:

> ✅ *The alert was for a login from a new country (Spain). I checked with the user's manager. The user is on holiday in Spain. The login also used MFA. This was a normal login, not an attacker, so I closed the alert.*

Five sentences. Each one has **one** idea. It's longer, but it's **faster** to read.

### The comma problem

A comma **cannot** join two complete sentences in English.

❌ *The server is down, I am restarting it.*
✅ *The server is down. I am restarting it.*
✅ *The server is down, **so** I am restarting it.*
✅ *The server is down, **and** I am restarting it.*

(This mistake is called a **comma splice**. You'll learn more ways to join sentences in Week 10.)

### How long should a sentence be?

For clear professional writing, a good **average** is **15 to 20 words** per sentence. Some can be shorter. A sentence over **30 words** is usually too long: cut it in two.

> 💭 **Pause and think:** A function in code should do **one** thing. If it does five things, it's hard to read and hard to fix. A sentence is the same. One sentence, one idea. Look at your last WhatsApp message in English. How many ideas were in each sentence?

---

## Summary (read twice)

- A sentence needs a **subject** + a **verb** + a **complete idea**. English always needs a subject: *It is raining. There is a problem.*
- **Word order:** subject → verb → object → place → time. The verb comes straight **after** the subject (not at the end, like Urdu).
- *always, often, never* go **before** the main verb, but **after** *is/are*.
- With *be*: *The password **is** weak.* Not *The password weak.* Not *I am agree.*
- **Capitals:** first word, *I*, names, places, companies, products, languages, days, months, acronyms. Write tech names **exactly**: *GitHub, JavaScript, PowerShell*.
- **Fragment** = a piece of a sentence. Add the missing subject or verb.
- **Run-on** = too many ideas. **One idea, one sentence.** A comma can't join two sentences. Aim for **15 to 20 words**.

---

## Checklist: tick when done

- [ ] Found the subject and the verb in ten sentences.
- [ ] Wrote five sentences in the order: subject, verb, object, place, time.
- [ ] Copied the "tech names" table, and added three more names I use.
- [ ] Fixed five fragments.
- [ ] Cut one run-on sentence into short sentences.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**The 3 a.m. test.** Before you save a ticket note, a commit message or an email, imagine a tired colleague reading it at 3 a.m., months from now, with no chance to ask you. Would they understand **what** you did, **where**, and **why**? If not, add the missing subject, verb or detail.

## Study tip

**Read your writing aloud.** Run-on sentences are easy to hear: you run out of breath. Fragments are easy to hear too: they sound "unfinished". When you read your writing aloud, put a full stop wherever you naturally stop to breathe.

---

## Revision questions

1. What **two** things does every English sentence need?
2. Find the subject and the verb: (a) *The new firewall blocks port 23.* (b) *All the logins from that IP failed.* (c) *Marta is my mentor.*
3. Put the words in the right order: (a) *restarted / I / the server / yesterday* (b) *every night / runs / the backup / on the main server* (c) *checks / always / Kev / his queue*
4. Add the missing subject: (a) *Is a problem with the VPN.* (b) *Is very important to use MFA.* (c) *Checked the logs.*
5. Correct the capital letters: *yesterday i installed wireshark on my windows laptop in liverpool.*
6. Is it a fragment or a sentence? Fix the fragments. (a) *Because the password was weak.* (b) *The user clicked the link.* (c) *The new VPN server in the office.*
7. Fix the comma splice in two ways: *The alert is a false positive, I am closing it.*

## Homework

1. **Find five sentences** in a security news story. Underline the subject once and the verb twice.
2. **Rewrite a ticket.** Take Bilal's first note: *checked ip. bad. on abuse list. blocked. user not clicked. closed*. Rewrite it as 4 or 5 full sentences. You can invent details (an IP address, a time).
3. **Your own writing.** Look at three messages you wrote in English this week (chat, email, notes). Find **one** fragment or run-on in each. Fix them, and add the mistakes to your "My mistakes" page.

---

## Connections: how today links to everything else

- **4300COMP (Java):** a Java statement needs the right parts in the right order, and a `;` at the end. An English sentence needs a subject, a verb, the right order, and a full stop.
- **Python Module:** clean code has one action per line. Clear English has one idea per sentence.
- **Week 4:** timelines. Every line of an incident timeline is a full, short sentence: *At 14:05, the user clicked the link.*
- **Week 10:** joining ideas. Today you learned to **cut** long sentences. In Week 10, you'll learn to **join** short ones in the right way (*because, although, which...*).
- **Tomorrow:** questions and negatives.

## End of English, Chapter 6

That evening, Bilal opened his 15 tickets again, one by one, and rewrote every note.

It took him an hour and a half. The first one took twenty minutes. The last one took two.

> *checked ip. bad. on abuse list. blocked. user not clicked. closed*

became:

> *I checked the source IP (185.220.101.47). It is on two public abuse lists for phishing. I added it to the firewall blocklist at 11:20. The user did not click the link in the email, so there is no impact. Closing as true positive, no impact.*

He looked at it for a long time. Five sentences. Every one had a subject and a verb. Every one had **one** idea. Somebody at 3 a.m. could read it in ten seconds and know everything.

On Tuesday morning, he had a message on Teams from Marta. It was one sentence, of course.

> *Your new notes are better than half the notes in this SOC. Don't tell Kev I said that.* 🙂

---

## A word for you before you sleep

Today you learned the smallest, most important piece of English: the sentence. Subject, verb, complete idea, full stop. It sounds simple, and it is. But simple things done well are the foundation of everything. Every report, every essay, every email you'll ever write is just sentences, one after another. If every sentence is clear, the whole thing is clear. Tomorrow: questions.

---

## Notes (hard words explained)

- **[N1] Note (in a ticket):** a short piece of writing in a ticket (in a system like Jira or ServiceNow) that says what someone did or found.
- **[N2] Sentence:** a group of words with a subject and a verb that gives one complete idea. In writing, it starts with a capital letter and ends with a full stop (or ? or !).
- **[N3] Subject:** the person or thing that does the action, or that the sentence is about. Usually at the start.
- **[N4] Object:** the person or thing that the action happens **to**. In *The firewall blocked the IP*, the object is *the IP*.
- **[N5] Emphasis:** making something stronger or more important, so the reader notices it.
- **[N6] Acronym:** a short word made from the first letters of other words: *MFA = Multi-Factor Authentication*.
- **[N7] Fragment:** a piece of something broken. In grammar, a piece of a sentence that is not complete.
