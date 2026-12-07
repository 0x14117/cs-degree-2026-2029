# English Week 14, Day 2: Responsible Disclosure: Reporting to a Company You Don't Know

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours, a web browser (you'll look at one real `security.txt` file)

---

## Yesterday, today, tomorrow

- **Yesterday:** **the bug report**: Dan's four questions (Can I make it happen? What should happen? What happens instead? How bad is it?), titles, environment, steps to reproduce, expected and actual, frequency, severity vs priority, security impact, evidence, and the tone rule: about the code, not the coder. Bilal's 413 bug was fixed without a single question.
- **Today:** **responsible disclosure**: how to report a security problem to an organisation you **don't** work for, where nobody knows you and nobody asked you to look. What to do, what **not** to do, how to find the right contact, and how to write a report that is neutral, honest and impossible to mistake for a threat.
- **Tomorrow:** the workshop: write a full bug report.

## Our story: The folder in the search results (English, Chapter 67)

On Sunday evening, Bilal was searching for a print shop to make posters for Ayesha's school: they wanted a printed photo of the competition winners. He found a small Liverpool company, **Mersey Print & Copy** (it didn't exist outside this story), and clicked the third search result.

It wasn't their home page. It was a plain white page with a list of file names, the kind of page a web server shows when nobody has told it not to. The title said ***Index of /orders/2026/***. The file names were dates and surnames: `2026-05-14_Hughes_wedding.pdf`, `2026-05-15_Patel_invoice.pdf`, dozens of them.

Bilal took his hands off the keyboard.

He knew exactly what this was: a directory listing, left open by mistake, and indexed by a search engine. Anyone in the world could see the customers' names. If he clicked one of those files, he would probably see an address, a phone number, maybe more.

He didn't click. He took a screenshot of the page as it was, with the list of names, and closed the tab.

On Monday, he told Marta. He half expected her to be pleased, or to say it was none of his business. She was neither.

"You didn't open any of the files?" she asked.

"No."

"You didn't try other folders? Change `2026` to `2025`?"

"No."

She nodded slowly. "Good. Because if you had, it wouldn't matter how good your intentions were. In the UK, the Computer Misuse Act doesn't care about intentions. Accessing data you're not authorised to access is the problem." She sat down. "What you did was **find** something by accident, in a public search result, and **stop**. That's the right thing. Now there's a second right thing: tell them. Carefully."

"How do I tell a company I don't know that their website is leaking customer data, without sounding like I'm threatening them?"

Marta smiled. "That," she said, "is today's lesson."

Kev, at the next desk, turned around. "I'll tell you how **not** to do it," he said. "My first bug bounty report, when I was twenty. Four lines. *Your site is hacked, I found a big vulnerability, how much will you pay me?*" He shook his head. "They called it extortion. Banned me from the programme. Fair enough, to be honest."

> **Big question for you:** Bilal found a problem by accident and stopped. Kev, at twenty, found a problem and asked for money. Both of them found real vulnerabilities. What's the difference between a security researcher and a criminal, if it isn't **what** they find? Is it what they do next? How they **write** about it?

---

## Today's goals

By the end of today, you will be able to:

1. Explain **responsible disclosure**, **vulnerability disclosure policies** and **bug bounties**.
2. Know what you **must not** do before and while reporting, and why.
3. Find the **right contact** (including `security.txt`).
4. Write a short, safe **first-contact** message.
5. Write a full **disclosure report**: summary, asset, steps, impact, what you did and didn't do, suggested fix.
6. Use a **neutral, cooperative** tone: no threats, no demands, no exaggeration.

---

## Part 1: Disclosure, policies and bounties

**Responsible disclosure** (also called **coordinated disclosure**): when you find a vulnerability in someone else's system, you tell **them** privately first, give them time to fix it, and only talk about it publicly (if at all) after it's fixed, or after an agreed time.

**Vulnerability disclosure policy (VDP)**: a page where an organisation says **how** it wants to receive reports, **what** you may test, and that it won't take legal action against people who follow the rules (this promise is often called **safe harbour**).

**Bug bounty programme**: a VDP that also **pays** rewards for valid reports, usually through a platform such as HackerOne or Bugcrowd. Each programme has a **scope**: the systems you're allowed to test, and the things you mustn't do.

| | You were invited to test? | Payment? |
|---|---|---|
| **Accidental discovery** (Bilal) | No | No: never ask |
| **VDP** | Only what's in scope, following the rules | Usually no |
| **Bug bounty** | Only what's in scope, following the rules | Possibly, decided by the programme |

⚠️ **The law.** In the UK, the **Computer Misuse Act 1990** makes unauthorised access to computer systems a crime, whatever your reasons. Other countries have similar laws. A VDP or bounty programme is your **permission**, and only for what it says. Outside that, don't test. If you find something by accident, **stop**, and report it.

---

## Part 2: What not to do

Before you write anything, make sure you haven't done (and won't do) any of these.

| Don't | Why |
|---|---|
| **access more data** than you needed to see the problem | every extra file is more unauthorised access, and more harm to real people |
| **download, keep or share** any personal data | it's not yours; it may be illegal to keep |
| **test further** (other folders, other accounts, other inputs) without permission | that turns an accident into an attack |
| **ask for money** or say *if you don't...* | that's extortion: it's a crime, and it destroys trust |
| **threaten to publish** or set ultimatums[N1] | same |
| **post about it publicly** before it's fixed | attackers read social media too |
| **exaggerate** | if they find you've overstated it, they'll doubt everything else |
| **send full details to a general address** (`info@`, a contact form) | the wrong person may read it, or forward it carelessly |

---

## Part 3: Finding the right contact

1. **Look for `security.txt`.** Many organisations publish a small text file at `https://their-site/.well-known/security.txt` that says who to contact about security problems. It's a real standard (RFC 9116). A typical one looks like this:
   ```
   Contact: mailto:security@example.com
   Expires: 2027-01-01T00:00:00.000Z
   Policy: https://example.com/vulnerability-disclosure
   Preferred-Languages: en
   ```
2. **Look for a VDP or "Report a vulnerability" page** (often in the website's footer, or under *Security* or *Trust*).
3. **Search** for the company name + *security contact* or *bug bounty*.
4. **No security contact?** Send a **short first-contact message** to a general address asking for the right person. Don't include the details yet.
5. **For a serious problem with personal data**, and no reply after a reasonable time, you can ask for help from a national body: in the UK, the **NCSC** has guidance on vulnerability reporting. (You can ask your own security team or lecturer for advice first.)

---

## Part 4: The first-contact message

If there's no security contact, your first message has one job: **find the right person**, safely, without giving details to the wrong one.

> ***Subject:** Security issue on your website: who should I report it to?*
>
> *Hello,*
>
> *I've noticed a security problem on your website that may expose customer information. I'd like to report it privately to the person responsible for your website or IT security.*
>
> *Could you tell me who I should contact? I'll send the details to them directly.*
>
> *I'm not asking for anything in return.*
>
> *Kind regards,*
> *Bilal Khan*

**Notice:**
- **Short.** Four sentences.
- **Calm.** *a security problem... may expose*, not *a critical vulnerability* or *your site is hacked*.
- **No details** that could help an attacker if the wrong person reads it.
- ***I'm not asking for anything in return.*** For a small business that has never received a report like this, this one line can make the difference between a thank-you and a lawyer.

---

## Part 5: The disclosure report

When you have the right contact, send a full report. It's a bug report (yesterday) with extra parts, because the reader doesn't know you, didn't ask you, and may be worried.

| Part | What to write |
|---|---|
| **Summary** | One or two sentences: what the problem is, and why it matters. (BLUF) |
| **Affected asset** | The exact URL, system or product, and version if known. |
| **How I found it** | Briefly and honestly: *by accident, in a search result*, or *while testing under your VDP*. |
| **Steps to reproduce** | The **minimum** steps that show the problem. Numbered. |
| **Impact** | What could happen, and to whom. **Careful words** for what you haven't confirmed. |
| **What I did and didn't do** | Very important when the reader doesn't know you. Be specific. |
| **Evidence** | Screenshots, **redacted** (hide names, addresses, data). |
| **Suggested fix** | Optional, short, labelled as a suggestion. |
| **Next steps** | You're happy to help; you'll keep it private; (if you plan to) when you'd like an update. |

### The language of "what I did and didn't do"

This section protects **you** and reassures **them**. Use the **past simple** for single actions and the **present perfect** for the state now:

> *I **viewed** the directory listing once, on 17 May at about 19:40 UK time.*
> *I **did not open** any of the files.*
> *I **did not try** any other folders or addresses.*
> *I **have not kept** any copies, except one screenshot of the file list, which I **have redacted**.*
> *I **have not shared** this with anyone except one colleague, for advice.*

### Careful words for impact

You often **can't** confirm impact without accessing more data, which you mustn't do. So use **careful** language (Week 6, Week 11):

| ❌ Over-claiming | ✅ Careful and honest |
|---|---|
| *All your customers' data has been stolen.* | *The file names suggest that the files contain customer orders, which **may** include names, addresses and phone numbers.* |
| *Hackers are already using this.* | *Because the page appears in search results, **anyone** searching could find it.* |
| *This is a critical vulnerability.* | *I'd consider this **serious**, because it **appears** to expose personal data publicly.* |

---

## Part 6: Tone: neutral, cooperative, never a threat

The reader may be a small-business owner who has never heard the word *vulnerability*. Or a busy security team that gets a hundred reports a week, half of them rubbish. Either way, your tone decides whether they **trust** you.

| ❌ Threatening or emotional | ✅ Neutral and cooperative |
|---|---|
| *Your website is hacked!!!* | *I've found a security problem on your website.* |
| *You need to fix this immediately or...* | *I'd recommend restricting access to this folder as soon as possible.* |
| *How much do you pay for bugs?* | (say nothing about payment, unless there's a published bounty programme, and then follow its rules) |
| *I will post this on social media if you don't reply.* | *I'm keeping this private. Could you let me know when it's fixed?* |
| *This is a very basic mistake.* | (say nothing: describe the problem, not the people) |
| *Your security is terrible.* | *Thank you for looking into this.* |

**A note on deadlines.** In professional disclosure, researchers often agree a **timeline** with the organisation (for example, publishing details after 90 days if it's fixed, or by agreement). For an accidental discovery at a small company, you usually don't need a public deadline at all. If you never hear back, ask for advice rather than going public.

> 💭 **Pause and think:** Kev's first report asked for money. He says now that he wasn't trying to be a criminal: he'd read online that companies pay for bugs, and he didn't know the rules. The company read his words, not his intentions. In writing, especially to strangers, your **words** are all they have. How much of being trusted, in your career, will depend on how you write to people who've never met you?

---

## Summary (read twice)

- **Responsible (coordinated) disclosure:** report **privately** first; give time to fix; publish only after, if at all.
- **VDP** = how to report + what you may test + often **safe harbour**. **Bug bounty** = a VDP that may pay. **Scope** = what's allowed.
- **The law:** unauthorised access is a crime (UK: Computer Misuse Act 1990). Found something by accident? **Stop. Report.**
- **Don't:** access more, download, keep, test further, ask for money, threaten, post publicly, exaggerate, send details to `info@`.
- **Contact:** `/.well-known/security.txt` → VDP page → search → a short first-contact message asking for the right person.
- **Report:** summary, asset, how I found it, minimal steps, impact (careful words), **what I did and didn't do**, redacted evidence, suggested fix, next steps.
- **Tone:** neutral, calm, cooperative. *I'm not asking for anything in return.* No threats, no demands, no blame.

---

## Checklist: tick when done

- [ ] Explained responsible disclosure, VDP, bug bounty and scope in my own words.
- [ ] Learned the "don't" list.
- [ ] Looked at one real `security.txt` file (for example, on a large company's website) and noted the contact and policy lines.
- [ ] Wrote a first-contact message for an imaginary small business.
- [ ] Wrote a "what I did and didn't do" section of five sentences.
- [ ] Rewrote three threatening sentences as neutral ones.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write the "what I did and didn't do" section first.** Before you describe the vulnerability, write down exactly what you did: every page you viewed, every input you tried, every file you opened or didn't open. It does three things: it makes you honest with yourself about whether you went too far; it reassures the reader; and if anything is ever questioned later, you have a clear record, written at the time.

## Study tip

**Read a real VDP.** Many large organisations publish their vulnerability disclosure policy (search for *vulnerability disclosure policy* + a big company or government department you know). Read one completely. Note: what's **in scope**, what's **out of scope**, what you **mustn't do**, how to **report**, and what they **promise** you. Notice the language: careful, clear, legal-but-plain. It's excellent reading practice, and essential knowledge for your career.

---

## Revision questions

1. Explain in one sentence each: (a) responsible disclosure (b) VDP (c) bug bounty (d) scope (e) safe harbour.
2. Name **five** things you must **not** do when you find a vulnerability by accident.
3. Where would you look first for a company's security contact? What's the full path?
4. Write a first-contact message (under 60 words) for a company with no security contact. You've found that their online shop shows other customers' order numbers in the page source.
5. Rewrite in a neutral tone: (a) *YOUR SITE IS BROKEN AND ANYONE CAN SEE YOUR DATA!!!* (b) *Fix it in 24 hours or I'll tweet about it.* (c) *How much will you pay me for this bug?*
6. Write three sentences for a "what I did and didn't do" section, using the past simple and the present perfect.
7. Make these impact sentences careful and honest: (a) *All your customers' credit cards have been stolen.* (b) *This is the worst vulnerability I've ever seen.*

## Homework

1. **security.txt hunt.** Check five websites you use (large companies, your university, a government site) for `/.well-known/security.txt`. How many have one? Write down what each one contains.
2. **Write a full report** for Bilal's Mersey Print & Copy discovery, using the table in Part 5. (Tomorrow's workshop will give you a different case: this is extra practice.)
3. **Say it.** Explain out loud, in 45 seconds, why Kev's first bug bounty report went wrong, and what he should have written. Record it.

---

## Connections: how today links to everything else

- **Week 6:** careful language: *may*, *appears to*, *I'd consider*.
- **Week 11:** the honest passive, cause, condition and effect.
- **Week 13:** emails to people you don't know: subject lines, short first messages, *Dear / Hello*, *Kind regards*.
- **Yesterday:** the bug report: steps, expected and actual, evidence.
- **Tomorrow:** the workshop: a complete bug report.
- **Week 21:** writing to people you don't know: cover letters and LinkedIn.
- **Your degree:** ethics, law and professional practice in cyber security. Disclosure is where all three meet.

## End of English, Chapter 67

The Mersey Print & Copy website had no `security.txt`, and no security page. It had a contact form and an email address: `hello@`.

Bilal sent the short first-contact message: four sentences, no details, and *I'm not asking for anything in return*.

The reply came on Tuesday afternoon, from someone called Carol.

> *Hi Bilal, thanks for getting in touch. It's just me and my son here, and he does the website. I've copied him in. Please tell him what you found. Carol*

He sent the full report to Carol's son, Jamie. Summary, the URL, how he'd found it, two steps to reproduce, impact in careful words, a five-line "what I did and didn't do", the redacted screenshot, and a one-line suggested fix: *Turn off directory listing for the website, and move the order files out of the public web folder.*

Jamie replied the same evening.

> *Mate. I had no idea. I set up that folder two years ago so Mum could download orders from her phone, and I forgot it was public. It's gone now. I've asked Google to remove it from the search results. Thank you for not opening the files, and for explaining it so clearly. Mum wants to know if you need anything printed. On the house.*

Bilal wrote back: *Thanks, but there's no need. I'm just glad it's fixed.*

Then he thought about Ayesha's poster. The photo of the competition winners, printed properly, for the school wall.

He wrote again: *Actually, there is one thing. I'll pay, of course.*

The poster arrived in Mardan two weeks later. It was much bigger than he'd asked for. In the bottom corner, in small letters, someone had printed: ***With thanks from Mersey Print & Copy, Liverpool.***

---

## A word for you before you sleep

Today's lesson was about more than English. It was about the moment in a security career when you know something that could hurt people, and you have to decide what to do with it. The right answer is almost always the same: stop, don't take anything, and tell the right person, clearly and calmly. The English matters because the reader can't see your intentions. They can only see your words. Write words that make it easy to trust you. Tomorrow: the workshop.

---

## Notes (hard words explained)

- **[N1] Ultimatum:** a final demand, with a threat of what will happen if it isn't met (*Do this by Friday, or...*).
- **Directory listing:** a web page, created automatically by a web server, that shows all the files in a folder. Usually it should be turned off.
- **Indexed:** (by a search engine) found, stored and made searchable.
- **Extortion:** getting money from someone by threats. A serious crime.
- **On the house:** free (said by a business, especially a pub or shop).
