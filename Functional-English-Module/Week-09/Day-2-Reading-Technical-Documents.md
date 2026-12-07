# English Week 9, Day 2: Reading Technical Documents: Docs, CVEs, CVSS and Advisories

**Type:** Lecture
**Time:** about 1 hour 30 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours (or highlighters), a computer (optional: to look at real examples on nvd.nist.gov and cve.org)

---

## Yesterday, today, tomorrow

- **Yesterday:** **reading skills**: skim first, scan for facts, read in detail only what matters; guess words from context; read in chunks; noun stacks (read from the right); and the dangerous small words (*not, only, unless, through, prior to, default*). Marta read an advisory in twenty seconds.
- **Today:** the documents security people read every day: **READMEs and documentation**, **man pages**, **CVE entries**, **CVSS scores** and **security advisories**. How each one is built, where the important information lives, and the special language they use.
- **Tomorrow:** the workshop. You'll read two **real** CVEs (one famous, one very famous) and explain them in your own words.

## Our story: Through (English, Chapter 42)

At 15:40 on the same Thursday, a new advisory arrived. This time, Marta was in a meeting, and Bilal read it alone.

> ***Ferrowave Security Bulletin FSB-2026-011: Critical vulnerability in Ferrowave MFT Server***

Ferrowave MFT was the system Northstar used to send large files to clients and suppliers: contracts, designs, payroll files for the accountants. It faced the internet. Bilal's stomach tightened.

He did it properly. **Skim:** a critical vulnerability, unauthenticated, remote code execution. **Scan:** the version table.

> ***Affected versions:** Ferrowave MFT Server 4.0 through 4.3.1*
> ***Fixed version:** 4.3.2*

He opened the asset list. *Ferrowave MFT Server: version 4.3.1. Upgraded: January 2026.*

He breathed out. *We upgraded in January. To 4.3.1. So we're up to date.* He wrote his sticky note:

> ***Ferrowave MFT: Affected: no (we run 4.3.1). No action.***

He was sticking it on his monitor when Dan walked past, on his way back from the kitchen, and read it over his shoulder. Since the Jenkins note, Dan stopped at Bilal's desk most days.

"Ferrowave," said Dan. "We use that for the build artefacts. Did they say which versions?"

"Four point oh to four point three point one," said Bilal. "We have four point three point one. So we're..." He stopped, because Dan's face had changed.

"*Through* four three one?" said Dan. "Or *before* four three one?"

Bilal looked at the screen. ***4.0 through 4.3.1.***

"*Through*," he said. "Up to four three one."

"*Through* means **including**," said Dan quietly. "Like an American saying *Monday through Friday*. Friday's included. Four three one is **in** the range. You're affected."

Bilal felt his face go hot, then cold. He read the line again. *Through.* He'd read it as *to*, and in his head, *to* had meant *up to, but not including*, the way he'd learned ranges at school in Mardan: *Class 1 to Class 5*, where nobody was ever quite sure about Class 5.

"I need to tell Ravi," he said. "Now."

"You do," said Dan. And then, because Dan was Dan, he added: "Off-by-one error. Happens to everyone. I've done it in code a hundred times."

Ravi's team patched the MFT server to 4.3.2 that evening, in an emergency change window. The next morning, the vendor added a line to the bulletin: ***This vulnerability is being actively exploited.***

> **Big question for you:** Bilal did everything right: he skimmed, he scanned, he checked the asset list. And he still nearly missed it, because of one small word that means something slightly different in his head. How do you protect yourself from a mistake you don't know you're making? Is it better to be faster, or to have someone else check?

---

## Today's goals

By the end of today, you will be able to:

1. Find your way around a **README** and technical **documentation**, and read a **man page** synopsis.
2. Read a **CVE entry**: the ID, the description, the CWE and the references.
3. Decode the standard **CVE sentence**: *[vulnerability] in [component] in [product] [versions] allows [attacker] to [impact] via [method]*.
4. Read **version ranges** correctly: *before, prior to, through, up to and including, and earlier, and later*.
5. Read a **CVSS** score and vector, and explain why **severity** is not the same as **risk to us**.
6. Find the six key sections of a **security advisory**, and understand its typical phrases.

---

## Part 1: READMEs, documentation and man pages

### READMEs and documentation

Almost every software project has a **README**: the first file you should read. Most READMEs and documentation sites use the same sections, in roughly the same order:

| Section | What it tells you |
|---|---|
| **Overview / About / Introduction** | What it is and what it does. (Skim this.) |
| **Requirements / Prerequisites** | What you need **before** you start: versions, other software, permissions. |
| **Installation / Getting started** | Step-by-step instructions. (Read this in **detail**.) |
| **Usage / Examples** | How to use it, often with commands. |
| **Configuration** | Settings you can change. |
| **Known issues / Limitations** | What doesn't work. (Security people **always** read this.) |
| **Changelog / Release notes** | What changed in each version. Look for *security*, *fix*, *CVE*. |
| **License / Contributing** | Legal and community information. |

**Documentation language** uses the **imperative**[N1] (the basic verb, no subject) for instructions:

> ***Run** the installer as an administrator. **Set** `DEBUG` to `false` in production. **Do not expose** port 8080 to the internet.*

Watch for **boxes** with these labels. They're there because someone, somewhere, got it wrong:

| Label | Meaning |
|---|---|
| **Note** | useful extra information |
| **Tip** | a helpful shortcut |
| **Important** | you must know this |
| **Warning** / **Caution** | something can break, or be unsafe |
| **Deprecated** | old; still works, but will be removed. Stop using it. |

### Man pages

On Linux, `man <command>` opens the **manual page**. It's dense, but it always has the same sections: **NAME**, **SYNOPSIS**, **DESCRIPTION**, **OPTIONS**, **EXAMPLES**, **SEE ALSO**. Skim **NAME** and **DESCRIPTION**, scan **OPTIONS**, and go straight to **EXAMPLES** if there is one.

The **SYNOPSIS** has its own grammar:

| Symbol | Meaning | Example |
|---|---|---|
| `[ ]` | optional | `ls [OPTION]... [FILE]...` |
| `...` | you can repeat it | `[FILE]...` = one or more files |
| `< >` or *italics* | replace with your own value | `ssh <user>@<host>` |
| `|` | choose one | `[-4|-6]` |

---

## Part 2: The CVE entry

A **CVE**[N2] (*Common Vulnerabilities and Exposures*) is a public ID for one specific vulnerability, so everyone in the world can talk about the same bug.

| Part | Example | What to notice |
|---|---|---|
| **ID** | `CVE-2014-0160` | `CVE` - **year** it was registered - **number**. The year isn't always the year it was published. |
| **Description** | one or two dense sentences | the most important part. (See below.) |
| **CWE** | `CWE-125: Out-of-bounds Read` | the **type** of weakness. A family of bugs. |
| **CVSS score** | `7.5 HIGH` | how severe it is, in general. (See Part 4.) |
| **References** | links to advisories, patches, articles | where to read more. |
| **Dates** | published, last modified | when the world found out, and when the entry changed. |

Some **CWEs**[N3] you'll see often: *CWE-79* (cross-site scripting), *CWE-89* (SQL injection), *CWE-787* (out-of-bounds write), *CWE-125* (out-of-bounds read), *CWE-20* (improper input validation), *CWE-22* (path traversal), *CWE-287* (improper authentication), *CWE-502* (deserialization of untrusted data).

### The CVE sentence

CVE descriptions are written in a very compressed style, but most of them follow the **same pattern**. Once you know it, you can decode almost any CVE:

> **[Vulnerability type]** in **[component]** in **[product]** **[versions]** **allows** **[attacker]** **to** **[impact]** **via** **[method]**.

Here's a real one, the famous **Heartbleed** bug. Read it first, then look at the table.

> *The (1) TLS and (2) DTLS implementations in OpenSSL 1.0.1 before 1.0.1g do not properly handle Heartbeat Extension packets, which allows remote attackers to obtain sensitive information from process memory via crafted packets that trigger a buffer over-read, as demonstrated by reading private keys, related to d1_both.c and t1_lib.c, aka the Heartbleed bug.*
>
> (Source: the official CVE record for CVE-2014-0160.)

| Part | Heartbleed |
|---|---|
| **Component** | the TLS and DTLS implementations |
| **Product + versions** | OpenSSL 1.0.1 **before** 1.0.1g (so 1.0.1g is **fixed**) |
| **What's wrong** | they don't properly handle Heartbeat Extension packets |
| **Attacker** | **remote** attackers (from the network, no login mentioned) |
| **Impact** | obtain sensitive information from process memory |
| **Method** | **via** crafted packets that trigger a buffer over-read |
| **Proof** | *as demonstrated by* reading private keys |
| **Extra** | *related to* two source files; *aka* (= also known as) Heartbleed |

**In plain English:** *Some versions of OpenSSL had a bug in a feature called Heartbeat. An attacker on the internet could send a specially made message and get the server to send back pieces of its memory, which could include passwords and even the server's private keys.*

### The vocabulary of CVE descriptions

| Phrase | Meaning |
|---|---|
| ***allows*** *X* ***to*** *do Y* | makes it possible for X to do Y |
| ***remote*** attacker | an attacker over the network, not sitting at the machine |
| ***local*** attacker | an attacker who already has access to the machine |
| ***unauthenticated*** | without logging in (very serious) |
| ***authenticated*** / *with valid credentials* | must log in first (less serious) |
| ***arbitrary code*** | **any** code the attacker chooses |
| ***execute*** *code* / ***RCE*** | run code (remote code execution) |
| ***crafted*** *request / packet / file* | specially made by the attacker to trigger the bug |
| ***via*** | by means of, using |
| ***obtain sensitive information*** | read data they shouldn't see |
| ***escalate privileges*** | get more rights (e.g. user → admin) |
| ***bypass*** *authentication* | get past the login without the right password |
| ***cause a denial of service (DoS)*** | crash it or make it unusable |
| ***in the context of*** *the user / the application* | with the same rights as that user or application |
| ***improper / insufficient*** | not done correctly / not enough |

---

## Part 3: Version ranges (where Bilal went wrong)

This is the most important reading skill of the week. Read every version range **twice**.

| Wording | 4.3.1 affected? | Fixed version |
|---|---|---|
| *versions **before** 4.3.1* | **No** | 4.3.1 |
| *versions **prior to** 4.3.1* | **No** | 4.3.1 |
| *versions **earlier than** 4.3.1* | **No** | 4.3.1 |
| *versions 4.0 **through** 4.3.1* | **YES** | the next one |
| *versions **up to and including** 4.3.1* | **YES** | the next one |
| *version 4.3.1 **and earlier*** / ***and below*** | **YES** | the next one |
| *versions 4.0 **to** 4.3.1* | ⚠️ **probably yes**, but unclear: check the fixed version | look for it |
| *versions **from** 4.0* / *4.0 **and later*** | yes (if 4.3.1 ≥ 4.0) | none yet? |
| `< 4.3.1` | **No** | 4.3.1 |
| `<= 4.3.1` | **YES** | the next one |

**The safe habit:** **don't trust the range alone.** Always find the **fixed version** too, and compare it with **your** version. If you run the fixed version or later, you're safe from this bug. If not, you're affected.

---

## Part 4: CVSS: how severe is it?

**CVSS**[N4] (*Common Vulnerability Scoring System*) gives a vulnerability a **score from 0 to 10**. You'll mostly see version 3.1. (Version 4.0 was released in 2023, and is slowly being adopted.)

| Score | Severity |
|---|---|
| 0.0 | None |
| 0.1 – 3.9 | Low |
| 4.0 – 6.9 | Medium |
| 7.0 – 8.9 | High |
| 9.0 – 10.0 | Critical |

### The vector string

The score comes from a **vector**: a short code that describes the vulnerability. Heartbleed's (CVSS 3.x) is:

> `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N` → **7.5 High**

| Code | Means | Heartbleed | In plain English |
|---|---|---|---|
| **AV** | Attack Vector: **N**etwork, **A**djacent, **L**ocal, **P**hysical | **N** | from anywhere on the internet |
| **AC** | Attack Complexity: **L**ow, **H**igh | **L** | easy |
| **PR** | Privileges Required: **N**one, **L**ow, **H**igh | **N** | no login needed |
| **UI** | User Interaction: **N**one, **R**equired | **N** | no victim has to click anything |
| **S** | Scope: **U**nchanged, **C**hanged | **U** | stays within the vulnerable component |
| **C / I / A** | impact on **C**onfidentiality, **I**ntegrity, **A**vailability: **H**igh, **L**ow, **N**one | **H / N / N** | attackers can **read** secrets, but can't change data or crash it |

### Severity is not risk

A CVSS score tells you how bad a bug is **in general**. It doesn't tell you how bad it is **for us**. That's Week 6: **risk = likelihood × impact, in our context.** Ask:

- Do we **use** the affected product and version?
- Is it **exposed** (to the internet, to all staff)?
- Is it **being exploited** right now? (Check the US agency CISA's **Known Exploited Vulnerabilities** catalogue, and the advisory itself.)
- What **data** or systems sit behind it?

A **9.8 Critical** on a test server that's switched off is a lower risk than a **7.5 High** on our internet-facing file transfer server that's being actively exploited. (Ask Bilal.)

---

## Part 5: The security advisory

A **security advisory**[N5] (or *bulletin*) is the vendor's official document about a vulnerability in their product. Different vendors use different titles, but almost all advisories have these six parts:

| Section | Other names | What to do with it |
|---|---|---|
| **1. Summary** | *Overview, Description* | **skim**: what is it? |
| **2. Affected products and versions** | *Affected versions, Vulnerable products* | **scan**: compare with **your** asset list |
| **3. Severity / CVSS** | *Rating, Risk* | **scan**: how urgent? |
| **4. Impact** | *Details, Technical details* | **detail**, if you're affected |
| **5. Solution** | *Fixed versions, Remediation, Updates* | **detail**: what exactly must we do? |
| **6. Workarounds / Mitigations** | *Interim measures* | **detail**: what can we do **now**, if we can't patch yet? |

(Often there are also **Acknowledgements**: who found it; and a **Revision history**: when the advisory changed. **Always check the revision history** when you come back to an advisory: Ferrowave added *actively exploited* the next morning.)

### Advisory language

| Phrase | What it really means |
|---|---|
| *Customers are **strongly advised** to upgrade.* | Upgrade. Soon. |
| *We **are aware of** reports of limited, targeted exploitation.* | Attackers are already using it. |
| *There is **no evidence** of exploitation **at this time**.* | We don't know of any attacks **yet**. (It may change.) |
| ***No workaround** is available.* | You can only fix it by patching. |
| *Successful exploitation **could** allow...* | If an attacker uses it, they **could**... |
| *This issue **is resolved** in version X.* | X is the fixed version. |
| *...**in certain configurations**.* | Maybe not all systems. Check yours. |
| *...**out of an abundance of caution**.* | We're not sure it's serious, but we're being careful. |

> 💭 **Pause and think:** Vendors write advisories carefully, because their reputation is at risk. Compare *"We are aware of reports of limited, targeted exploitation"* with *"Attackers are actively using this bug against our customers."* They mean almost the same thing. Why do you think the vendor chooses the first one? What does it tell you about reading **between the lines**? (Remember Week 6: the certainty scale. Vendors use it too.)

---

## Summary (read twice)

- **READMEs and docs:** overview → requirements → installation → usage → configuration → **known issues** → **changelog**. Imperatives for instructions. Read **Warning** and **Deprecated** boxes. **Man pages:** NAME, SYNOPSIS (`[ ]` optional, `...` repeat, `< >` your value, `|` choose), DESCRIPTION, OPTIONS, **EXAMPLES**.
- **CVE:** ID, description, CWE (weakness type), CVSS, references, dates.
- **The CVE sentence:** *[bug] in [component] in [product] [versions] allows [attacker] to [impact] via [method].* Know: *remote, unauthenticated, arbitrary code, crafted, via, bypass, escalate privileges, denial of service, in the context of.*
- **Version ranges:** *before / prior to / earlier than* → that version is **safe**. *through / up to and including / and earlier* → that version is **affected**. Always check the **fixed version**.
- **CVSS:** 0–10; Low, Medium, High (7.0+), Critical (9.0+). Vector: AV, AC, PR, UI, S, C, I, A. **Severity ≠ risk to us.** Check use, exposure, exploitation, data.
- **Advisory:** summary → affected → severity → impact → **solution** → **workarounds**. Check the **revision history** when you return.

---

## Checklist: tick when done

- [ ] Opened a real README (any project on GitHub) and found its sections.
- [ ] Read the SYNOPSIS of one man page (for example, `man ssh`) and explained its brackets.
- [ ] Decoded the Heartbleed sentence into the eight parts, without looking.
- [ ] Wrote the version-range table in my notebook, and put *through* on my grammar card.
- [ ] Read Heartbleed's CVSS vector, code by code, and explained each part in plain English.
- [ ] Learned the six parts of an advisory and the eight advisory phrases.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write the one-line note.** After reading any advisory, write one line, like Bilal's sticky note: ***Affected: yes/no (we run X). Fix: Y. Workaround: Z. Urgent: yes/no (why).*** It forces you to find the four facts that matter. And if someone checks your note (like Dan), they can catch your mistake in five seconds. A note that someone else can check is worth more than a perfect reading that only exists in your head.

## Study tip

**Decode one CVE a day.** Go to cve.org or nvd.nist.gov, and look up any recent CVE. Copy its description into your notebook, and split it into the parts of the CVE sentence: *component, product, versions, attacker, impact, method*. Then write it in one plain-English sentence. Five minutes a day. After a month, CVE descriptions will feel like normal English. (They are: just very compressed.)

---

## Revision questions

1. In which README section would you find: (a) what you need before installing; (b) what doesn't work yet; (c) what changed in version 2.1?
2. In a man page SYNOPSIS, what do these mean: (a) `[ ]` (b) `...` (c) `< >`?
3. Split this (invented) CVE description into its parts (component, product and versions, attacker, impact, method): *A path traversal vulnerability in the file download function of ExampleCMS before 3.4.2 allows remote unauthenticated attackers to read arbitrary files via a crafted URL.*
4. Are you affected? You run version **5.2.0**. (a) *Affected: versions prior to 5.2.0.* (b) *Affected: 5.0 through 5.2.0.* (c) *Affected: 5.1.x and earlier.* (d) *Affected: `<= 5.2.0`.*
5. What severity is each CVSS score? (a) 9.8 (b) 6.5 (c) 7.0 (d) 3.1
6. Explain in plain English: `AV:N/AC:L/PR:N/UI:R`.
7. A vendor says: *"There is no evidence of exploitation at this time."* What does it mean? What should you do next week?

## Homework

1. **Two real CVEs.** Look up two recent CVEs on cve.org or nvd.nist.gov, for products you know (a browser, an OS, a VPN, a web framework). For each, write: the CVE sentence parts; the CVSS score and severity; a one-line plain-English explanation.
2. **One real advisory.** Find one vendor advisory (for example, from Microsoft, Cisco, Fortinet or Apache). Find the six sections. Write the one-line note: ***Affected... Fix... Workaround... Urgent...*** for an imaginary company that uses that product.
3. **Say it.** Record yourself explaining Heartbleed in 45 seconds to someone who isn't technical (Jake, the History student).

---

## Connections: how today links to everything else

- **Yesterday:** skimming, scanning, guessing and noun stacks. CVE descriptions are full of noun stacks (*Heartbeat Extension packets*, *process memory*, *buffer over-read*).
- **Week 6:** risk = likelihood × impact. CVSS is **severity**; you still have to judge **risk** for your organisation.
- **Week 7:** *in* vs *within*; today, *before* vs *through*. Small words in instructions and ranges decide what people do.
- **Tomorrow:** the workshop: two real CVEs, explained in your own words.
- **Week 14:** bug reports. You'll **write** in the same compressed, exact style that you're learning to **read** today.
- **Week 17:** the security report. Every finding in a pentest report has a CVSS score, a description and a remediation, just like a CVE.

## End of English, Chapter 42

The next morning, Bilal wrote an email to the SOC team. He took a long time over the subject line.

> ***Subject:** Reading version ranges — "through" includes the last version (Ferrowave near-miss)*
>
> *Hi all,*
>
> *Yesterday, I read the Ferrowave bulletin (FSB-2026-011) and decided we were not affected, because we run 4.3.1 and the range was "4.0 through 4.3.1". I read "through" as "up to, but not including". It means "including". We **were** affected. Dan noticed it, and Ravi's team patched to 4.3.2 last night. This morning, the vendor confirmed the bug is being actively exploited.*
>
> *I've added a line to our advisory checklist: **"Always compare our version with the FIXED version, not only the affected range."***
>
> *Thanks,*
> *Bilal*

Marta read it at her desk, and came over.

"You told everyone about your own mistake," she said.

"Yes."

"Why?"

Bilal thought about it. "Because if I made it, someone else will make it. And next time, Dan might not be walking past."

Marta nodded slowly. "In some teams, people hide mistakes like that," she said. "In good teams, they send emails like this one." She paused. "This is a good team."

Kev replied to everyone, five minutes later:

> *Through = including. Like "I'll be in the pub from 6 through 11". Sound, la. 👍*

---

## A word for you before you sleep

Today you learned to read the documents that security people read every day, and you learned that they're written in a code: a compressed, careful language with its own grammar. *Allows remote unauthenticated attackers to execute arbitrary code via crafted requests* looks frightening at first. Now you can take it apart, piece by piece, like a packet in Wireshark. Tomorrow, you'll do exactly that, with two of the most famous vulnerabilities in history.

---

## Notes (hard words explained)

- **[N1] Imperative:** the form of a verb used for instructions and orders: the basic verb, with no subject. *Run the script. Don't open the file.*
- **[N2] CVE (Common Vulnerabilities and Exposures):** a public list of known security vulnerabilities, each with a unique ID like CVE-2014-0160. The programme is run by the MITRE Corporation, with funding from the US government.
- **[N3] CWE (Common Weakness Enumeration):** a list of **types** of software weakness. A CVE is one specific bug; a CWE is the family it belongs to.
- **[N4] CVSS (Common Vulnerability Scoring System):** an open standard for rating how severe a vulnerability is, from 0 to 10.
- **[N5] Advisory / bulletin:** an official notice from a vendor (or a government agency) about a security problem and what to do about it.
