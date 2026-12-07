# English Week 9: Hints for the Practice Exercises

Open this file only when you've been stuck on an exercise for **10 minutes**. Read **only** the hint for that exercise, then close this file and try again.

---

## Section A: Skimming and scanning

**A1.** *Is it about...? Which ones...?* → general idea → skim. *What is the...? When...?* → one fact → scan. *What exactly...? What are the steps?* → detailed.

**A2.** Read only: the title, the first sentence, the headings, and the first sentence under each heading. Don't read the rest. *Talvik* is the product name: does the company use it?

**A3.** Look for **shapes**: numbers with dots (versions), the words *default*, *turned on / off*, and the heading that mentions businesses.

**A4.** Three words in each group. Use Day 1, Part 3. *in the wild* and *under active attack* go with *exploited*.

**A5.** Two are false. One is about scanning, one is about reading everything first.

---

## Section B: Guessing words, noun stacks and small words

**B6.** *un-* not; *mis-* wrongly; *de-* reverse / remove; *pre-* before; *over-* too much / beyond; *non-* not; *re-* again; *-able* can be.

**B7.** (a) After the colon, the writer explains it: definition. (b) *Unlike...* = contrast: the opposite of *full of mistakes*. (c) *such as* = example. (d) *so you don't need...*: the result explains it (or: word parts: *super-* = above). (e) Its job: a past verb; what did the server do with memory to anyone who asked?

**B8.** The last word is the head: *page, request, gateway, token, client*. Then read backwards: *a page for admin login*.

**B9.** Put a `/` before *who*, before the verb phrase, before a preposition phrase (*to the management interface*, *on the server*), and before *until*.

**B10.** The five words: *Only, except, by default, However, unless*. For each: does it make the risk bigger or smaller for us? What must we check?

---

## Section C: CVE and CVSS language

**C11.** *prior to / before / `<`* → that version is **outside** (safe). *through / and earlier / up to and including* → that version is **inside**. Then compare 7.3.0 with the number. Three yes, three no.

**C12.** 0.1–3.9 Low; 4.0–6.9 Medium; 7.0–8.9 High; 9.0–10.0 Critical.

**C13.** Use the table in Day 2, Part 2. Start with the ones you're sure about.

**C14.** *[vulnerability] in [component] in [product] [versions] allows [attacker] to [impact] via [method].* The method is a parameter in the URL. *authenticated* is important: they must log in.

**C15.** AV:**L** = local (already on the machine). AC:**H** = hard. PR:**L** = needs a normal user account. C/I/A all **H** = the impact is serious **if** it works. Compare: Heartbleed is network, low complexity, no login.

---

## Section D: Advisories and explaining

**D16.** *Overview* → ? *Vulnerable Products* → ? *Remediation* = how to fix. *Interim Measures* = until you can fix. *Risk Rating* → ? *Technical Details* → what the bug does.

**D17.** Turn the vendor's careful words into what a colleague would say: (a) *Upgrade soon.* (b) *Attackers are...* (c) *We don't know of...* (d) *The only fix is...* (e) *We're not sure it's serious, but...*

**D18.** Compare 11.2.0 with *11.0 through 11.2.0* (through = including!). Fixed: 11.2.1. Is there a workaround? Is it exploited? Internet-facing + exploited + critical = ?

**D19.** Analogy idea: a back door to the building's control room that opens without a key. Say: *serious, attackers are using it, we're fixing it today / we expect to...* No *11.2.0*, no *authentication bypass*, no *CVSS*.

**D20.** Risk = likelihood × impact **for us**. Bug A: likelihood? (switched off, not connected, not exploited). Bug B: likelihood? (internet-facing, exploited). Impact? (client contracts). The CVSS score is not the answer.
