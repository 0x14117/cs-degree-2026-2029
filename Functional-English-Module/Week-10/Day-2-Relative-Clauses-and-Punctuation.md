# English Week 10, Day 2: Relative Clauses and Punctuation: *which, that, who*, and the Comma That Deletes Everything

**Type:** Lecture
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours

---

## Yesterday, today, tomorrow

- **Yesterday:** **linking words**: seven jobs (addition, contrast, cause, result, condition, purpose, example), three types (*and / but / so*; *because / although / if*; *however / therefore*), their punctuation, and the classic mistakes (*although... but*, *despite of*). Bilal's six correct sentences became three clear ones.
- **Today:** **relative clauses** (*who, which, that, whose, where, when*): a way to join a sentence to a **noun**. The difference one comma makes. Then **punctuation** for professional writing: commas, colons, semicolons, brackets, apostrophes and quotation marks. And how to write **commands, file names and error messages** inside a sentence.
- **Tomorrow:** the workshop: turn a pile of short sentences into one clear explanation for all staff.

## Our story: Which (English, Chapter 47)

On Monday, Kev asked Bilal to write a short wiki page for the night shift: how to clean up the old log files on the SIEM collector when its disk filled up. Kev had a script for it, but nobody else knew how to use it.

Bilal wrote it carefully, with Kev's commands, and published it at lunchtime. The most important line was this one:

> *Run `cleanup.sh` on the collector, and delete the log files, which are older than 90 days.*

At 22:40 that night, Nadia sent him a message on Teams. He was at home, revising for a networking test. He nearly didn't look at it.

> ***Nadia:** Hi Bilal, quick q about your wiki page. "Delete the log files, which are older than 90 days." Does that mean delete ALL the log files (because they're all older than 90 days)? Or only the ones that are older than 90 days? Because there are 6 months of logs on there and Priya said we need to keep 90 days for the auditors. Not touching anything till you confirm 🙂*

Bilal read his sentence again. Then he read Nadia's question again. Then he felt the cold feeling that he now recognised as the feeling of a small word, or in this case a small mark, doing something he hadn't meant.

*The log files, which are older than 90 days.* With the comma, the sentence said: *delete the log files*. All of them. And then, as extra information, by the way: *they're older than 90 days*.

What he'd meant was: *delete the log files that are older than 90 days.* No comma. Only those ones.

One comma. Six months of logs. The auditors.

> ***Bilal:** Only the ones older than 90 days!! Sorry, my mistake: the comma changes the meaning. Fixing the page now. Thank you for asking. Please don't delete anything newer than 90 days.*
> ***Nadia:** Ha, thought so. That's twice I've saved you now. You owe me a brew.*

He fixed the page at 22:47. Then he lay on his bed and looked at the ceiling for a while.

*In. Through. Which.* A preposition, a version range, a comma. Each time, someone had saved him: Nadia, Dan, Nadia again. Each time, because they'd **asked**.

He thought of the last line on the escalation page. *If you're not sure, ask. Nobody will be angry with you for asking.* He'd written it for new analysts. He hadn't expected it to protect **him**.

> **Big question for you:** Bilal's comma could have deleted three months of logs that the auditors needed. Nadia stopped it because she asked. In security, we often say that people are the weakest link. But in this story, a person was the strongest link: she noticed something strange and asked before acting. What makes someone ask, instead of just doing what the instructions say? How do you build a team where people ask?

---

## Today's goals

By the end of today, you will be able to:

1. Join information to a noun with ***who, which, that, whose, where, when***.
2. Tell **defining** relative clauses (no commas: *the files that are older than 90 days*) from **non-defining** ones (commas: *the collector, which runs Linux*), and know why the difference matters.
3. Leave out the relative pronoun when you can, and shorten clauses: *the email (that) Amira received*, *files older than 90 days*.
4. Use **commas, colons, semicolons, brackets, apostrophes and quotation marks** correctly in professional writing.
5. Write **commands, file names, paths and error messages** inside sentences clearly and safely.

---

## Part 1: Relative clauses

A **relative clause**[N1] gives information about a noun. It comes **straight after** the noun, and starts with a **relative pronoun**.

| Pronoun | For | Example |
|---|---|---|
| ***who*** | people | *The analyst **who** found the bug was Nadia.* |
| ***which*** | things | *The server **which** crashed is FS-02.* |
| ***that*** | people or things (in defining clauses) | *The server **that** crashed is FS-02.* |
| ***whose*** | possession (people or things) | *The user **whose** password leaked has been contacted.* |
| ***where*** | places (physical or digital) | *the folder **where** the logs are stored* |
| ***when*** | times | *the night **when** the backup failed* |

**Two sentences become one:**
> *Amira received an email. The email contained a fake link.* → *Amira received an email **that** contained a fake link.*
> *Kev wrote a script. Nobody else knew how to use it.* → *Kev wrote a script **that** nobody else knew how to use.*

⚠️ **Don't repeat the noun or add a pronoun:** ❌ *the email that **it** contained a link*, ❌ *the script that nobody knew how to use **it***. The relative pronoun **replaces** *it*.

---

## Part 2: Defining or non-defining? (The comma that deletes everything)

This is the most important part of today.

| | **Defining** | **Non-defining** |
|---|---|---|
| **Job** | tells you **which one(s)**. Without it, you don't know which. | adds **extra** information about something you already know. |
| **Commas** | **no** commas | **commas** around it |
| **Pronouns** | *who, which, **that*** | *who, which* (**never** *that*) |
| **Example** | *Delete the log files **that are older than 90 days**.* | *Check the collector**, which runs on Linux**.* |
| **Meaning** | only **some** files: the old ones | there's only one collector; by the way, it runs Linux |

### The same words, two meanings

> **A.** *Delete the log files **that are older than 90 days**.* → Delete **only** the old ones. Keep the rest.
> **B.** *Delete the log files**, which are older than 90 days**.* → Delete **all** the log files. (And, by the way, they're all old.)

> **A.** *The users **who clicked the link** must reset their passwords.* → only the users who clicked.
> **B.** *The users**, who clicked the link,** must reset their passwords.* → all the users (and they all clicked).

**The test:** cover the clause. Does the sentence still say **which ones** you mean?
- If **no** (*Delete the log files*: which ones?!) → it's **defining** → **no commas**.
- If **yes** (*Check the collector*: there's only one) → it's **non-defining** → **commas**.

**In instructions, rules and policies:** a wrong comma here can change **what people delete, block or allow**. Read every relative clause twice.

### Names and unique things are always non-defining

> *Priya Shah**, who** is Head of Security, approved it.*
> *FS-02**, which** stores the HR files, was patched last night.*
> *Liverpool**, where** Bilal lives, ...*

---

## Part 3: Shorter relative clauses

### Leave out the pronoun (when it's the object)

In **defining** clauses, if the pronoun is the **object** of the verb after it, you can leave it out. This is very common in natural English.

> *The email **(that)** Amira received was fake.* (Amira received **it**: object → can leave out)
> *The script **(that)** Kev wrote deletes old logs.*
> ⚠️ *The email **that** contained the link was fake.* (**it** contained: subject → must keep)

### Shorten with *-ing*, past participle, or an adjective phrase

| Full clause | Shorter |
|---|---|
| *users **who are working** from home* | *users **working** from home* |
| *the email **that was sent** at 09:12* | *the email **sent** at 09:12* |
| *files **that are older than** 90 days* | *files **older than** 90 days* |
| *accounts **that have** admin rights* | *accounts **with** admin rights* |
| *the server **which is located** in room 4* | *the server **in** room 4* |

These shorter forms are everywhere in technical writing. They're also a noun phrase, so read them as one **chunk** (Week 9).

### *which* for a whole idea

***which*** after a comma can refer to the **whole** previous sentence:
> *The attacker deleted the logs**, which** made the investigation much harder.* (= deleting the logs made it harder)

This is useful in reports, but don't confuse it with a non-defining clause about the last noun.

---

## Part 4: Punctuation for professional writing

You know capitals and full stops (Week 2). Here are the other marks you'll need.

### Commas

| Use | Example |
|---|---|
| between items in a list | *We checked the firewall, the proxy**,** and the mail gateway.* (The comma before *and* is optional in British English. Be consistent.) |
| after an introductory word, phrase or clause | ***However,** ... / **At 09:12,** ... / **If MFA is enabled,** ...* |
| before *and, but, so* joining two sentences | *The scan finished**,** and it found two open ports.* |
| around non-defining clauses and extra information | *FS-02**,** which stores HR files**,** was patched.* |
| **NOT** between two full sentences alone | ❌ *The scan finished, it found two ports.* (comma splice) |
| **NOT** between a subject and its verb | ❌ *The list of affected users**,** is attached.* |

### Colon ( : )

A colon says: ***here it is***. What comes after **explains**, **lists** or **gives an example** of what came before. The part **before** a colon must be a full sentence.

> *We found three problems**:** an open port, a default password and missing logs.*
> *The cause was simple**:** the certificate had expired.*
> ❌ *The problems are**:** an open port and...* (In careful writing, avoid a colon straight after a verb. Use: *The problems are an open port and...* or *There are two problems: ...*)

### Semicolon ( ; )

A semicolon joins two **closely related** full sentences, without a linking word, or before a connector like *however*. Use it rarely. A full stop is almost always fine.

> *The patch fixes the bug**;** it doesn't remove the attacker's accounts.*
> *The disk was full**;** therefore, the backup failed.*

### Brackets ( )

For **extra** information the reader can skip, and for **abbreviations** the first time you use them.

> *We enabled multi-factor authentication **(MFA)** for all staff.* (After that, just write *MFA*.)
> *The attacker used a known exploit **(CVE-2021-44228)**.*
> *Two laptops **(both in Sales)** were affected.*

### Apostrophes ( ' )

| Use | Example |
|---|---|
| short forms | *it**'s** (= it is / it has), don**'t**, we**'ve*** |
| possession, one owner | *Kev**'s** script, the user**'s** password, the server**'s** disk* |
| possession, plural owner ending in *-s* | *the users**'** passwords, the analysts**'** desks* |
| ⚠️ ***its*** (no apostrophe) = belonging to it | *The server lost **its** connection.* |
| ⚠️ **no** apostrophe for normal plurals | ❌ *two laptop**'s***, ❌ *the CVE**'s*** → ✅ *two laptops, the CVEs* |

### Quotation marks ( " " or ' ' )

For **exact** words: what someone said, the text of an error, a subject line, a button name.

> *The user saw the message **"Your account has been locked."***
> *Click **"Report phishing"** in Outlook.*

(British English often uses single quotes ('...'), and American English double ("..."). Either is fine. Be consistent.)

> 💭 **Pause and think:** Punctuation marks are like the symbols in a programming language: `;`, `:`, `,`, `()`, `""`. In code, one wrong symbol can stop the program, or worse, make it do something different without any error. In English, a wrong comma rarely stops the reader. It's worse: it changes the meaning **silently**, like Bilal's *which*. Which is more dangerous: an error that crashes, or an error that runs?

---

## Part 5: Commands, file names and error messages in sentences

In security and IT writing, you constantly mix **English** with **computer text**: commands, file names, paths, IP addresses, error messages. Here are the rules that keep them clear and safe.

| Rule | ❌ | ✅ |
|---|---|---|
| **1. Mark computer text** with `code` formatting (in Markdown, Teams, Slack, Jira and most wikis: backticks), so the reader knows exactly where it starts and ends. | *Run cleanup.sh --days 90 on the collector.* | *Run `cleanup.sh --days 90` on the collector.* |
| **2. Never change it** to fit English: keep capitals, spelling, spaces and symbols **exactly**. | *Open Etc/Hosts.* | *Open `/etc/hosts`.* |
| **3. Keep sentence punctuation outside** the code. | *Run `sudo systemctl restart nginx.`* | *Run `sudo systemctl restart nginx`.* |
| **4. Don't start a sentence** with lowercase computer text. Rephrase. | *`grep` finds the lines.* | *The `grep` command finds the lines.* / *Use `grep` to find the lines.* |
| **5. Show placeholders** clearly, and say what to replace. | *Run ssh user@host.* | *Run `ssh <username>@<hostname>`, replacing `<username>` with your account name.* |
| **6. Long or multi-line commands** go in a **code block**, on their own lines, not inside a sentence. | (a 3-line command inside a paragraph) | a separate block, with one sentence before it saying what it does |
| **7. Quote error messages exactly**, in quotation marks or code. Don't paraphrase them: people search for the exact text. | *It said something about permission.* | *The script failed with `Permission denied (publickey)`.* |
| **8. Dangerous commands get a warning first**, not after. | *Run `rm -rf /var/log/old/*`. This deletes everything in that folder.* | ***Warning: this permanently deletes all files in the folder.** Check the path, then run `rm -rf /var/log/old/*`.* |

---

## Summary (read twice)

- **Relative pronouns:** *who* (people), *which* (things), *that* (both, defining only), *whose* (possession), *where* (places), *when* (times). No extra *it*.
- **Defining** (no commas): tells you **which ones**. **Non-defining** (commas, never *that*): extra information. **Cover test:** without it, do you know which ones? No → defining.
- **One comma can change the meaning:** *Delete the files that are old* ≠ *Delete the files, which are old.*
- **Shorter:** leave out object pronouns (*the email Amira received*); *-ing* / past participle / *older than* / *with*.
- **Commas:** lists, after introductions, before *and/but/so* joining sentences, around extra information. Not between two sentences; not between subject and verb.
- **Colon** = here it is (after a full sentence). **Semicolon** = two related sentences (rarely). **Brackets** = extra info; abbreviations the first time. ***its*** vs ***it's***; no apostrophe for plurals.
- **Computer text:** `code` formatting, never changed, punctuation outside, placeholders explained, warnings **before** dangerous commands, error messages exact.

---

## Checklist: tick when done

- [ ] Joined five pairs of sentences with *who, which, that, whose, where*.
- [ ] Wrote three pairs of sentences (defining vs non-defining) where the comma changes the meaning.
- [ ] Did the cover test on Bilal's wiki sentence and explained it out loud.
- [ ] Shortened five relative clauses (*-ing*, past participle, *older than*, *with*).
- [ ] Wrote one example for each punctuation mark in Part 4.
- [ ] Rewrote three sentences with commands, following the rules in Part 5.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Read your instructions as the most literal person in the world.** Before you publish an instruction, a rule or a wiki page, read it as if you were a computer, or a very tired analyst at 3 a.m. who will do **exactly** what the words say and nothing else. *Delete the log files, which are...*: the literal reader deletes them all. If any sentence can be read two ways, rewrite it until it can't. (Programmers call this kind of reader a **parser**.)

## Study tip

**Collect comma pairs.** Every time you find a sentence where a comma changes the meaning, write both versions in your notebook, with a little drawing of what each one means. (The classic one: *Let's eat, Grandma!* vs *Let's eat Grandma!*) Funny examples are easier to remember. By the midterm, you'll have a page of them, and you'll never forget the rule.

---

## Revision questions

1. Join with *who, which, that, whose* or *where*: (a) *This is the analyst. She found the bug.* (b) *This is the folder. The logs are stored there.* (c) *The user has been contacted. His password leaked.* (d) *Kev wrote a script. It deletes old logs.*
2. Defining or non-defining? Add commas if needed. (a) *The laptops that were in Sales were encrypted.* (b) *FS-02 which stores HR files was patched.* (c) *Priya who is Head of Security approved it.* (d) *Users who don't have MFA must enable it by Friday.*
3. Explain the difference: (a) *Block the IP addresses that are on the list.* (b) *Block the IP addresses, which are on the list.*
4. Shorten: (a) *the email that was sent at 09:12* (b) *staff who are working from home* (c) *accounts that have admin rights* (d) *the report that Marta wrote*
5. Correct the punctuation: (a) *We checked three systems, the firewall the proxy and the gateway.* (b) *The server lost it's connection.* (c) *Two laptop's were affected.* (d) *The list of affected users, is attached.*
6. Add brackets for the abbreviation: *We use security information and event management to collect logs.*
7. Rewrite this instruction safely and clearly: *rm -rf /var/log/old/* deletes the old logs, run it on the collector.*

## Homework

1. **Comma pairs.** Write three pairs of security sentences where a comma before *which* or *who* changes the meaning. Draw or explain each meaning.
2. **A mini how-to.** Write a short how-to (5 to 8 sentences) for something you do on a computer (for example, checking your IP address, updating a package, or finding a file). Include at least two commands, one placeholder, one warning, and one relative clause. Follow every rule in Part 5.
3. **Say it.** Read your how-to aloud as if you were explaining it to a new analyst. How do you **say** the commands? (*Run "sudo apt update", that's s-u-d-o, space, apt, space, update.*) Record it.

---

## Connections: how today links to everything else

- **Week 2:** comma splices; **Week 7:** articles and agreement. Today's punctuation finishes the set.
- **Week 6:** writing rules. Rules with relative clauses (*users who...*, *alerts that...*) need the right commas.
- **Week 9:** chunks and noun phrases. Shortened relative clauses (*files older than 90 days*) are chunks.
- **Yesterday:** linking words join sentences; relative clauses join information to **nouns**. Together, they turn lists into explanations.
- **Week 14:** bug reports. Commands, exact error messages and steps to reproduce use every rule in Part 5.

## End of English, Chapter 47

The next morning, Bilal went into the office early, on a day he didn't normally work, and found Nadia packing up at the end of her shift. He put a cup of tea on her desk.

"A brew," he said. "I owe you two, actually."

Nadia laughed. "I'll take it." She looked at him. "You know why I asked, right? It wasn't the comma. I don't know anything about commas."

"Then why?"

"Because six months of logs is a lot to delete, and the page said **delete**, and Priya told us about the auditors last month." She shrugged. "When a page tells you to delete something big, you ask. That's not English. That's just... security."

Bilal thought about this on the way to his lecture. Nadia didn't know about defining and non-defining clauses. She'd never need to. She'd caught his mistake with something better than grammar: she knew **what the instruction was for**, and it didn't match.

That afternoon, he added a line to the wiki template, at the top of every how-to page:

> ***Before you delete, disable or block anything: if the instruction could mean more than one thing, ask the author first.***

And under it, in smaller letters:

> *(This line exists because Nadia asked.)*

---

## A word for you before you sleep

Today's lesson had a lot of small marks in it: commas, colons, semicolons, brackets, apostrophes, backticks. They can feel like decoration. They're not. They're the **syntax** of written English, and like syntax in code, a wrong one can change what the instruction does, without any error message. You don't need to be perfect with all of them this week. Start with the one that matters most in security: **the comma before *which***. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **[N1] Relative clause:** a part of a sentence that gives information about a noun, starting with *who, which, that, whose, where* or *when*. *The user **who reported the email** was in Finance.*
- **Parser:** a program that reads text (or code) and works out its structure and meaning, exactly and literally.
- **Retention (log retention):** how long data is kept before it is deleted. *Our log retention policy is 90 days.*
