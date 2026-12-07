# English Week 23, Day 3: Workshop: Edit to Excellent

**Type:** Workshop (practical)
**Time:** about 2 hours
**You need:** your English notebook (with your **Chunks** section), a pencil, two highlighters, a timer, a laptop, your phone (to record yourself), the **final polish checklist** from Day 2, and your Week 22 post-incident review (Task 4)

---

## Yesterday, today, tomorrow

- **Yesterday:** **tone and precision**: Pakistani English as a real variety, the patterns that Urdu and Pashto speakers carry into English (*I am having, kindly, revert back, discuss about, isn't it?*), not too humble and not too strong, vague words made precise, and the **final polish checklist**. Dr Okafor: three Englishes, and all of them real.
- **Today:** the workshop. You'll hunt for wavy lines in a "correct but translated" draft, repair collocations and phrasal verbs, fix tone and precision with real facts, take one of your own documents from good to **excellent** with an **edit log**, and read your executive summary aloud.
- **Tomorrow:** 20 practice exercises.

## Our story: Ten days (English, Chapter 113)

On Monday the sixteenth of November, ten days before the board, Bilal put the second draft of his report on Marta's desk. She didn't pick it up.

"I'm not editing this one," she said.

"But..."

"You are." She took a pencil out of the pot on her desk, the same kind she had used a week earlier, and held it out to him. "Wavy lines. Under everything that's correct but translated. Under everything that's too humble, too strong, or not precise enough. Use yesterday's checklist. One pass for each section. Don't try to see everything at once."

"How long have I got?"

"An hour. Then I'll read it after you, and we'll see what you missed."

He took the pencil and the report to the small meeting room with the broken blind, where nobody went. He set the timer on his phone.

The first pass, **purpose**, was quick. The second, **structure**, took longer: he moved the paragraph on costs from the end to just after the summary, because that was the first thing Helen Marsh would look for. On the third pass he read only the verbs, and found *performed an investigation* still hiding on page three, one that Marta had missed the week before. He drew a wave under it and felt strangely pleased.

On the fourth pass he used his own card, **My three**: articles, *he / she*, and *-ing* with states. He found *the attacker was having access*, twice. He found a *she* that should have been *he*. He found nine missing articles, all of them in front of the word *attacker*.

By the end of the hour there were thirty-one waves on the pages.

Marta read the report after him. She drew four more.

"Four," she said. "In June I'd have drawn forty." She put the pencil down. "And these four aren't grammar. Look." She pointed. "*The restore took some time.* How much time?"

"Fifty-four hours. From when the shares went down."

"So write it. A board member will ask. If it's on the page, they don't need to." She pointed to the next one. "*We are not 100% secure.* True. But a board doesn't hear *not 100%*. It hears *not secure*."

He changed it to: *No organisation can remove all risk. We have significantly reduced the risk of a similar attack.*

Then Fraser came in with two coffees, and Marta gave him the summary page. "Read it as Helen Marsh," she said.

Fraser read it twice, slowly. Then he put on a voice that was nothing like Helen Marsh's, and asked: "*And why didn't we just pay them? Wouldn't it have been quicker?*"

Bilal looked at the page. The decision not to pay was there, in one line: *No ransom was paid, in line with policy.* That was all.

"In line with policy isn't a reason," said Fraser, in his own voice. "It's where the reason lives. She'll want the reason."

Bilal wrote it out by hand, under the line: *paying does not guarantee that the files are returned; it does not stop the data from being published; it marks us as a company that pays; and our backups worked.* Four reasons. He'd turn them into a sentence later.

At half past five, Kev looked over the partition at the pencil marks.

"State of that," he said. "Is it worse?"

"It's better," said Bilal. "It just looks worse."

Kev read the summary over his shoulder, all the way to the end. Bilal waited for the joke.

"Sound," said Kev. And went back to his desk.

> **Big question for you:** Marta said: *In June I'd have drawn forty.* How do you know when you are getting better at something? Is it when you make fewer mistakes, or when you can find your own? And when do you stop editing: when the text is perfect, or when the changes are only a matter of taste?

---

## How to work today

1. **Read as the reader.** Before you edit, write at the top of the page **who** will read it and **what they need** to do or decide.
2. **One pass, one problem.** Don't try to fix everything at once. Use the eight sections of the final polish checklist, one at a time.
3. **Pencil first, changes after.** Mark everything first (waves), then rewrite. You'll see patterns.
4. **Keep an edit log.** Write down what you changed and why. That's how you learn your own patterns.
5. **Know when to stop.** When your changes are only a matter of taste (*important* or *significant*?), stop. The document is ready.

### The facts you'll need (the Leeds incident, fictional)

| What | Fact |
|---|---|
| Initial access | VPN login, shared supplier account *hb-leeds*, **Thu 15 Oct, 02:14 BST**, from 203.0.113.45. No MFA (30-day exception, never ended). No alert (supplier accounts excluded). |
| Possible data loss | About **2.1 GB** sent from the Leeds file server to 198.51.100.23, **Thu 15 Oct, 03:40–04:10**. Finance and Projects shares. Content **not yet known**. Forensic review due **27 Nov**. |
| Encryption | Began **~14:58, Fri 16 Oct**. Server disconnected **15:19**. Account disabled **15:22**. |
| Impact | About **40** Leeds staff without file shares for about **54 hours** (Fri ~15:00 to Sun 21:00); back to normal **Mon 19 Oct, 09:00**. About **one working day** of changes lost (Friday). |
| Ransom | Note found 16:30. **No payment.** Restore from Thursday night's backup (restore-tested in September). |
| Regulator | Reported to the **ICO**, Mon 19 Oct, 13:30, as a precaution (within 72 hours). |
| Actions done | End-date field and reminders for exceptions (30 Oct); every alert exclusion has an owner and an end date (30 Oct); individual Harbourline accounts with MFA (early November). |
| Actions open | Least-access permissions on Leeds shares (13 Nov, in progress); forensic review of the 2.1 GB and ICO update (27 Nov). |

---

## Task 1: The wavy-line hunt (20 minutes)

Here is a draft summary for the board. It's understandable. Most of it is grammatical. But it's "correct but translated" in many places, and it has problems of grammar, vocabulary, tone and precision.

Use a pencil. Draw a **wave** under every problem. Find at least **fifteen**. Then label each wave: **G** (grammar), **V** (vocabulary or collocation), **T** (tone), **P** (precision or certainty).

> *Respected Board Members,*
>
> *Kindly find below the summary of the incident which was happened in Leeds office on 16th October. As you all know, the ransomware did a big damage to the files. Attacker entered in the network by means of a supplier account on 15 October at 2:14 at night. The account was having access to all the shares of Leeds. We performed an investigation and made a determination that around 2.1 GB data was stolen. The IT team did the needful and the files were back up by Sunday. We did not paid the ransom because it is against the policy. We have discussed about the root cause in the PIR meeting, and now our systems are 100% secure. We will revert back to the board with the updation on the actions at the earliest. In case of any doubt, kindly feel free to contact the undersigned.*

Now **rewrite** it as a board summary of **120 to 160 words**. Use the fact table. Formal enough for a board; natural enough that nobody has to translate it back.

---

## Task 2: Collocations and phrasal verbs (15 minutes)

Each sentence has **one** word or phrase that is wrong or unnatural. Find it and correct it. Then copy the correct **chunk** into your Chunks notebook.

1. *We made a risk assessment of all supplier accounts.*
2. *The 30-day exception gave a big risk to the company.*
3. *If the problem continues, please make a ticket with the service desk.*
4. *All staff must use a powerful password of at least 14 characters.*
5. *The update broke the VPN, so we rolled back it.*
6. *Please log in to the portal and do the setup of your MFA app.*
7. *Based on the logs, it is strongly likely that the password came from the compromised mailbox.*
8. *After the meeting, the board did a decision to fund the new controls.*
9. *Harbourline came up a plan to give each engineer their own phone.*
10. *We need to backup the file server every night and test the restore every quarter.*

---

## Task 3: Tone and precision (20 minutes)

**(a) Too humble.** Bilal's first email to Helen Marsh, the Operations Director:

> *Respected Madam, I humbly request you to kindly spare some of your precious time to go through my attached report, if possible. Sorry for disturbing you. Waiting for your kind reply.*

Rewrite it in **40 to 60 words**: polite, confident, clear about what he wants and by when (the board is on Thursday 26 November).

**(b) Too strong.** A sentence from a colleague's notes for the board:

> *Harbourline was completely irresponsible and the board must immediately cancel their contract, because this will happen again.*

Rewrite it: blameless (Week 22), calibrated (Week 18), but still a clear **recommendation**. One or two sentences.

**(c) Vague to precise.** Use the fact table to make each sentence precise. Add numbers, dates, times, and the right level of certainty.

1. *The attack happened at night.*
2. *Lots of staff couldn't work for a while.*
3. *Some data was stolen.*
4. *The restore took a long time.*
5. *We fixed the MFA problem.*
6. *We'll finish the remaining actions soon.*

---

## Task 4: Edit to excellent, with an edit log (40 minutes)

Take your **Week 22 post-incident review** (Week 22, Day 3, Task 4). If you didn't write it, use any document of at least 400 words that you've written this year: a cover letter, an essay, a report.

1. At the top, write: **Reader:** ... **They need to:** ... (for example: *Reader: the board. They need to: understand what happened, trust that it's under control, and approve the remaining actions.*)
2. Make **eight passes**, one for each section of the final polish checklist (purpose, structure, sentences, your grammar list, vocabulary, tone, precision, final checks). Use a pencil. Set the timer: about **4 minutes** per pass.
3. Fill in your **edit log**, with at least **two** examples for each pass where you made a change:

| Pass | Number of changes | Example: before | Example: after | Why |
|---|---|---|---|---|
| 1. Purpose | | | | |
| 2. Structure | | | | |
| 3. Sentences | | | | |
| 4. My grammar list | | | | |
| 5. Vocabulary | | | | |
| 6. Tone | | | | |
| 7. Precision | | | | |
| 8. Final checks | | | | |

4. **Write** the clean version.
5. Then write a new **executive summary** of the whole document for the board: **150 words or fewer**, BLUF first (Week 12). You'll read this aloud in Task 5.
6. **Count.** Which pass found the most changes? That's where your attention should go first, every time. Write it at the bottom of your edit log: *My most important pass is ...*

---

## Task 5: Read it aloud, and answer Helen Marsh (15 minutes)

1. **Read** your 150-word executive summary aloud and **record** it. Aim for about one minute.
2. **Listen** once for **sound**: *v / w* (*very, VPN, we've*), *s*-clusters (*strong, school, spread*), word stress (*re-COV-er-y, in-VES-ti-gate, sig-NIF-i-cant-ly*), and a falling tone at the end of each sentence.
3. **Listen** once for **text**: is there any sentence where you stumbled? A sentence that is hard to **say** is usually hard to **read**. Edit it.
4. Fraser's question, as Helen Marsh: ***"And why didn't we just pay them? Wouldn't it have been quicker?"*** Prepare an answer of about **30 seconds**: a clear answer first, then two or three reasons, then one sentence that brings it back to what matters (the backups worked; the actions are in place). Calm, not defensive.
5. **Record** both again, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 23, executive summary + "why didn't we pay?", ___ min ___ s, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Wavy lines** (Task 1) | fewer than 8 problems found | 8–14 problems; the rewrite still has *kindly*, wrong certainty or vague times | 15+ problems found and labelled; a natural 120–160-word board summary with precise facts and *may have* |
| **Chunks** (Task 2) | fewer than 5 correct | 5–8 correct | 9–10 correct, and all ten chunks copied into the notebook |
| **Tone and precision** (Task 3) | still too humble or too strong; still vague | tone mostly right; some sentences still vague | a confident 40–60-word email with a date; a blameless, clear recommendation; six precise sentences with correct certainty |
| **Edit to excellent** (Task 4) | no edit log | edit log for some passes; clean version written | all eight passes logged with examples; clean version; executive summary of 150 words or fewer; *my most important pass* identified |
| **Speaking** (Task 5) | not recorded | recorded once; answer to *why didn't we pay?* defensive or unclear | recorded twice; about one minute; clear sounds and falling tones; a calm 30-second answer with reasons |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Found and labelled 15+ wavy lines, and rewrote the board summary (Task 1).
- [ ] Corrected ten collocations and phrasal verbs, and copied the chunks (Task 2).
- [ ] Rewrote the too-humble email, the too-strong sentence, and six vague sentences (Task 3).
- [ ] Edited my own document in eight passes, with an edit log and an executive summary (Task 4).
- [ ] Recorded my executive summary and my *why didn't we pay?* answer twice (Task 5).
- [ ] Gave myself a mark out of 10.

## Skill tip

**Find your most important pass.** Every writer has one or two passes that find most of their problems. For some people it's grammar; for others it's structure, or precision. After three or four edit logs, you'll know yours. Then, when there's no time for eight passes (and often there isn't: an email to the Head of Security in the middle of an incident), do **your** most important pass and the **read-aloud** pass. Two passes, two minutes, most of the problems.

## Study tip

**Edit other people's writing (kindly).** You learn to see problems faster in other people's writing than in your own, because you aren't reading what you *meant*, only what's on the page. Swap a short document with a classmate or colleague who is also learning. Use wavy lines, not corrections, and let them find the fix. Then swap back. This is exactly what Marta did for Bilal; one day you'll do it for someone else.

---

## Connections: how today links to everything else

- **Week 12:** BLUF in the executive summary.
- **Week 13:** email tone; the email to Helen Marsh.
- **Week 17:** findings and recommendations for a report.
- **Week 18:** hedging; calibrated certainty; Dr Okafor's red pen.
- **Week 20:** human numbers for non-technical readers; reading aloud.
- **Week 22:** blameless language; *may have*, not *must have*; the PIR you edited today.
- **Days 1 and 2:** chunks, phrasal verbs, Pakistani English, tone, precision, and the final polish checklist.
- **Week 24:** the full report and the board briefing on Thursday 26 November.

## End of English, Chapter 113

That night, on the bus home, Bilal took out the old six-page draft of the post-incident review, the one from October with Marta's eleven red marks. He'd kept it in the back of his folder.

He read the first page. *Ravi approved a 30-day exception. The attacker must have exfiltrated the Finance data.* He remembered being proud of it.

He took the pencil out of his pocket. He'd forgotten to give it back.

Without really deciding to, he started drawing waves. Under *must have*. Under *heroically*. Under a missing *the*, and another, and a *was having*. By the time the bus reached his stop he had found twenty-six things that he would never write now, and he hadn't needed to look at a checklist for any of them.

He sat for a moment with the pages on his knee while the bus waited at the stop.

Then he put the pencil away, and he got off, and he walked home in the cold, and he didn't tell anyone, because there was nobody to tell that you are now able to see your own mistakes. It isn't the kind of news that you ring home with.

But he wrote it in his notebook, at the bottom of the Chunks page, very small: *16 Nov. 26 waves. Nobody helped.*

---

## A word for you before you sleep

Today you did the most important job of a professional writer: you edited. Not someone else's text, but your own, slowly, pass by pass, with an edit log that shows you where your problems really are. You turned a "correct but translated" draft into natural board English, repaired chunks, found the right tone between humble and harsh, and replaced vague words with facts. In the story, Bilal found thirty-one problems in his own report, and Marta found only four more. Tomorrow: 20 exercises.

---

## Notes (hard words explained)

- **Edit (verb):** to make changes to a piece of writing to improve it. An **editor** is a person who does this.
- **Pass (in editing):** one complete reading of a document, looking for one kind of problem.
- **Edit log:** a record of the changes you made to a document, and why.
- **Executive summary:** a short summary at the start of a report, written for senior people who may read only that part.
- **A matter of taste:** a choice where neither option is wrong; it depends on what you personally prefer.
- **Defensive:** speaking as if you are being attacked, and protecting yourself instead of answering.
- **Partition:** a low wall that divides an office into separate areas.
- **State of that:** (UK, informal, northern) *look how bad that is!*
- **Sound:** (UK, informal, especially Liverpool) good, fine, OK.
- **Forensic review:** a detailed technical investigation of what happened, using logs and evidence.
