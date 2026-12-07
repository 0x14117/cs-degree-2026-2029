# English Week 9: Answers (with reasons)

**Read this only after you've tried the questions.**

Mark your answers in a different colour. When an answer is wrong, read the **reason**, then find the part of the lesson it comes from and read it again. Some answers are your own writing: the examples here show **one** good way.

---

## Contents

1. [Day 1: Skimming practice and revision questions](#day-1-skimming-practice-and-revision-questions)
2. [Day 2: Revision questions](#day-2-revision-questions)
3. [Day 3: Workshop](#day-3-workshop)
4. [Day 4: Practice exercises](#day-4-practice-exercises)
5. [Day 5: Quiz answers](#day-5-quiz-answers)

---

## Day 1: Skimming practice and revision questions

### The Patch Tuesday text (Part 2)

- **What?** Microsoft's March 2026 updates fix 64 vulnerabilities, and two of them are already being exploited.
- **Who for?** IT administrators and security teams who manage Windows, Office and Exchange.
- **Does it matter to a company that uses Exchange Server?** **Yes, urgently.** One of the two exploited bugs is a remote code execution bug in Exchange that needs no authentication. The text says: patch within 48 hours.

### Revision questions

**1.** (a) **skim** (b) **scan** (c) **detailed**.

**2.** Any five: the title; the summary or first paragraph; headings and subheadings; the first sentence of each paragraph; bold text, tables, lists and boxes; the last paragraph.

**3.** (a) *vulnerable, impacted, exposed, susceptible* (b) *patched, resolved, remediated, addressed, corrected* (c) *mitigation, interim measure, compensating control*.

**4.** (a) ***dormant*** = inactive, "sleeping", doing nothing for a time (clue: **definition** after the colon). (b) ***monolithic*** = made as one big single block (clue: **contrast**: *unlike... small, separate services*). (c) ***unencrypted*** = not encrypted (clue: **word parts**: *un-*).

**5.** (a) Head: ***review***. A review of the rules in a firewall. (b) Head: ***policy***. A policy that decides when user accounts are locked (for example, after too many wrong passwords).

**6.** (a) **Yes**: 3.2.1 is safe (*prior to* = before it). (b) **No**: 3.2.1 is affected (*through* = including).

**7.** The word ***only*** (and *not the default*). Only systems that expose the admin interface to the internet are at risk, and that isn't the default setting. So most systems are probably safe, but we must **check** our own configuration: someone may have changed the default.

---

## Day 2: Revision questions

**1.** (a) **Requirements / Prerequisites** (b) **Known issues / Limitations** (c) **Changelog / Release notes**.

**2.** (a) optional (b) you can repeat it (c) replace it with your own value.

**3.** Type: *path traversal*. **Component:** the file download function. **Product + versions:** ExampleCMS before 3.4.2 (3.4.2 is fixed). **Attacker:** remote unauthenticated attackers. **Impact:** read arbitrary (any) files. **Method:** via a crafted URL.

**4.** (a) **No** (*prior to 5.2.0*: 5.2.0 is outside). (b) **Yes** (*through*: included). (c) **No** (*5.1.x and earlier*: 5.2.0 is newer). (d) **Yes** (`<=` includes 5.2.0).

**5.** (a) **Critical** (b) **Medium** (c) **High** (d) **Low**.

**6.** An attacker can do it **over the network** (AV:N), it's **easy** (AC:L), they **don't need to log in** (PR:N), but a **user must do something**, such as click a link or open a file (UI:R).

**7.** It means: *we don't know of any attacks **yet***. It doesn't mean nobody is attacking. Next week, check the advisory's **revision history** again, because this line often changes. Plan to patch soon anyway: once a bug is public, attackers start looking at it.

---

## Day 3: Workshop

### Task 1: Scanning

(a) **Apache Log4j2** (the *log4j-core* part).
(b) First: **2.0-beta9**. Last: **2.15.0**.
(c) **2.12.2, 2.12.3 and 2.3.1** (*excluding security releases*).
(d) *An attacker **who can control log messages or log message parameters***.
(e) ***execute arbitrary code** loaded from LDAP servers*.
(f) **2.16.0** (and also 2.12.2, 2.12.3 and 2.3.1).
(g) **log4net** or **log4cxx** (or *other Apache Logging Services projects*).
(h) **10.0: Critical** (the maximum).

**An interesting detail:** 2.15.0 is still in the affected range, even though the description says that from 2.15.0 the behaviour was *disabled by default*. That's because the 2.15.0 fix turned out to be incomplete in some configurations (a second CVE, CVE-2021-45046, was published a few days later), and the record was updated. This is exactly why you **check the revision history**, and why *disabled by default* is weaker than *completely removed* (see question 6).

### Task 2: Decoding

**1. Chunks**, for example:
> *Apache Log4j2 2.0-beta9 through 2.15.0 / (excluding security releases 2.12.2, 2.12.3, and 2.3.1) / JNDI features / used in configuration, log messages, and parameters / do not protect / against attacker controlled LDAP / and other JNDI related endpoints.*

**2. Noun stacks**

| Noun stack | Head | Meaning |
|---|---|---|
| *JNDI features* | **features** | features (functions) of JNDI |
| *log message parameters* | **parameters** | the parameters (values) inside a log message |
| *JNDI related endpoints* | **endpoints** | servers or services that JNDI connects to |
| *message lookup substitution* | **substitution** | replacing lookup patterns (like `${...}`) inside messages with values |
| *security releases* | **releases** | versions released to fix security problems |

**3. The dangerous small words**
- ***through***: 2.15.0 is **included** in the affected range.
- ***excluding***: these three versions are **not** affected, even though they're inside the range.
- ***do not*** (protect): this is the bug itself: the protection is missing.
- ***when*** (message lookup substitution is enabled): a **condition**: the attack only works if this feature is on.
- ***by default***: off **unless someone turns it on**. It can still be turned on.
- ***completely***: the feature is **gone**; it can't be turned back on.
- ***specific to***: does the job of *only*: **only** log4j-core is affected, not the other projects.

**4. The CVE sentence**

| Part | Log4Shell |
|---|---|
| Component | JNDI features (used in configuration, log messages and parameters) |
| Product + versions | Apache Log4j2 2.0-beta9 through 2.15.0, excluding 2.12.2, 2.12.3 and 2.3.1 |
| What's wrong | they do not protect against attacker-controlled LDAP and other JNDI endpoints |
| Attacker | an attacker who can control log messages or their parameters (in practice, often anyone on the internet who can send text that gets logged) |
| Impact | execute arbitrary code |
| Method / condition | code loaded from LDAP servers, when message lookup substitution is enabled |

**5. The CVSS vector:** **AV:N** over the network; **AC:L** easy; **PR:N** no login needed; **UI:N** no victim has to do anything; **S:C** the scope **changes**: the attack can affect more than the vulnerable component (the whole server and what it can reach); **C:H / I:H / A:H** the attacker can read everything, change everything, and stop everything. It got the maximum because **anyone**, from **anywhere**, **easily**, with **no login** and **no help**, could take **full control**, and Log4j was in a huge number of applications.

**6.** ***Disabled by default*** means the feature is still in the software, but switched off. An administrator, a configuration file or another application can switch it **back on**, and then the system is vulnerable again. ***Completely removed*** means the code isn't there any more, so nobody can switch it on. **Removed is safer**: you don't have to trust that every configuration is right.

### Task 3: Three readers (examples)

**(a) For the SOC (written on 10 December 2021):**
> ***Affected:** probably yes: any Java app using log4j-core 2.0-beta9 through 2.15.0 (we need a full inventory, including dependencies). **Fix:** upgrade to 2.16.0 or later (2.12.2 / 2.3.1 for older Java). **Workaround:** follow Apache's guidance until upgraded; upgrade is the real fix. **Urgent:** YES: CVSS 10.0, exploited in the wild, internet-wide scanning.*

**(b) For Dan (about 75 words):**
> *Dan, CVE-2021-44228 (Log4Shell) affects log4j-core 2.0-beta9 through 2.15.0, except 2.12.2, 2.12.3 and 2.3.1. If an attacker gets a string like `${jndi:ldap://...}` into anything we log (headers, usernames, form fields), Log4j can load and run their code. Could you check every Java application, including indirect dependencies, and upgrade to 2.16.0 or later today? Please send me a list of the apps that use it, so we can check their logs.*

**(c) For Graham (about 75 words):**
> *Graham, a serious weakness has been found in a very common piece of software that thousands of companies use, including us. It's like discovering that a popular brand of door lock opens for anyone who knows a simple trick, and the trick is now public. Attackers are already trying it. We're checking all our systems today, and we're going to update everything affected as fast as we can. I'll update you by 5 p.m.*

### Task 4: A model spoken explanation (about 60 seconds)

> *Imagine a hotel receptionist who writes down everything guests say in a big book. That book is a log, and every computer system keeps one. Now imagine the receptionist has a strange habit: if a guest says "go to this address and follow the instructions there", the receptionist actually goes and does it. In December 2021, the world discovered that millions of computer systems had a receptionist like that, in a piece of software called Log4j. Attackers could send one short message, and the system would go and fetch their instructions, and run them. That's why it was so serious: it was easy, it was everywhere, and it gave attackers full control.*

---

## Day 4: Practice exercises

### Section A: Skimming and scanning

**A1.** (a) **skim** (b) **scan** (c) **detailed** (d) **skim** (e) **scan**.

**A2.** (1) Talvik R7 home routers have a security problem, and owners should update the firmware to 3.8.2. (2) Home users and small businesses that use R7 routers. (3) **No.**

**A3.** (a) **3.8.2** (b) **3.8.1** (*3.8.1 or earlier*) (c) the **remote management page** (d) **off** by default (e) that **remote management is disabled**.

**A4.**
- **affected:** *vulnerable, impacted, exposed*
- **fixed:** *patched, remediated, resolved*
- **temporary fix:** *workaround, mitigation, interim measure*
- **exploited:** *in the wild, under active attack, actively exploited*
1 mark for all twelve; ½ for nine to eleven.

**A5.** (a) **True** (b) **False**: when you scan, you **ignore** most words and look only for what you need. (c) **False**: skim first, and decide; read in detail only what matters. (d) **True** (e) **True**.

### Section B: Guessing words, noun stacks and small words

**B6.** (a) not patched (b) configured wrongly (c) remove the encryption; turn back into readable data (d) before logging in (e) going beyond the limit (too much data for the space) (f) not following the rules / requirements (g) issue again (h) can be exploited.
1 mark for 7 or 8; ½ for 5 or 6.

**B7.** (a) ***persistent*** = continues to exist; survives a restart (**definition**). (b) ***convincing*** = believable; looked real (**contrast**). (c) ***living-off-the-land*** = using tools that are already on the system, instead of bringing new malware (**example**). (d) ***supersedes*** = replaces (**definition** / the result after *so*). (e) ***leaked*** = let information out by accident (**the word's job**: a past verb about memory going out).

**B8.** (a) **page**: the page for admin login. (b) **request**: a request to change the firewall (rules). (c) **gateway**: a gateway that provides security for email. (d) **token**: a token (one-time code or link) for resetting a user's password. (e) **client**: the VPN client (app) used for remote access.

**B9.** For example:
(a) *A remote attacker / who sends a specially crafted request / to the management interface / can read any file / on the server.*
(b) *Customers / who cannot upgrade immediately / should disable the guest portal / until the update has been applied.*

**B10.**
(a) ***Only***: we're at risk **only if** our web interface is exposed to the internet. Check whether it is.
(b) ***except***: 9.4.2 and later are safe; **everything older** is affected.
(c) ***by default***: the feature is probably **on** in our systems too, unless someone turned it off. Assume we're vulnerable until we check.
(d) ***However***: the patch has a **side effect**: older clients will stop working. Test before rolling it out, and warn users.
(e) ***not... unless***: the attacker needs a **valid account** first. Lower likelihood, but stolen passwords are common, so it still matters.
1 mark for 4 or 5 good explanations.

### Section C: CVE and CVSS language

**C11.** (a) **no** (b) **yes** (c) **yes** (d) **yes** (e) **no** (f) **no**.

**C12.** (a) Critical (b) High (c) Medium (d) Critical (e) Medium (f) Low.

**C13.** 1-**d**, 2-**f**, 3-**g**, 4-**a**, 5-**b**, 6-**h**, 7-**c**, 8-**e**.

**C14.**
- **Component:** the search function
- **Product + versions:** Northwind HelpDesk before 5.6.3 (5.6.3 is fixed)
- **Attacker:** remote **authenticated** users (they must log in)
- **Impact:** read the database
- **Method:** via the `q` parameter (SQL injection)

**C15.** **AV:L** the attacker must already be **on the machine** (local); **AC:H** it's **hard** to exploit (special conditions); **PR:L** they need a **normal user account**; **UI:N** no victim needs to do anything; **S:U** the impact stays in the vulnerable component; **C:H / I:H / A:H** if it works, the impact is serious: read, change and stop everything.
It's **harder** to exploit than Heartbleed, because the attacker must already have local access **and** an account, **and** the attack is complex. Heartbleed needed none of these: anyone on the internet could do it, easily.

### Section D: Advisories and explaining

**D16.** (a) **Summary** (b) **Affected products** (c) **Solution** (d) **Workarounds** (e) **Severity** (f) **Impact**.

**D17.** (a) *Upgrade soon.* (b) *Attackers are already using this bug against some customers.* (c) *We don't know of any attacks yet (but that could change).* (d) *The only fix is to patch.* (e) *We're not sure this is serious, but we're fixing it to be safe.*

**D18.**
> ***Affected: YES** (we run 11.2.0 on two internet-facing servers; range is 11.0 **through** 11.2.0). **Fix:** upgrade to 11.2.1 or later. **Workaround:** restrict the admin interface to trusted internal IPs now. **Urgent: YES**: CVSS 9.8, unauthenticated, actively exploited.*

**D19.** Example (about 70 words):
> *Graham, a serious weakness has been found in the system that protects two of our servers. It's like discovering a back door to the building's control room that opens without a key, and some criminals already know about it. We're closing that door from the outside today, so only our own staff can reach it, and we're going to install the vendor's repair tonight. I'll confirm tomorrow morning when it's done.*

**D20.** Example (about 75 words):
> *We should fix **Bug B** first. Although Bug A has a higher CVSS score, the risk to us is low: the server is switched off and not connected, so the likelihood of an attack is very small. Bug B is on an internet-facing server, it's being actively exploited, and the server holds client contracts. Both the likelihood and the impact are high. CVSS measures severity in general; risk depends on our situation.*

---

## Day 5: Quiz answers

### Part A (1 mark each)

**1.** (b) skim it.
**2.** (b) no. *Prior to* = before; 4.2.0 is the fixed version.
**3.** (a) yes. *Through* = including.
**4.** (c) *gateway*. The last noun is the head.
**5.** (b) High (7.0 to 8.9).
**6.** (b) without logging in.
**7.** (b) *however*.
**8.** (c) configured wrongly.

### Part B (2 marks each)

**9.** (½ each) **fixed:** any two of *patched, resolved, remediated, addressed, corrected*. **affected:** any two of *vulnerable, impacted, exposed, susceptible*.

**10.** (1 each) (a) ***quarantined*** = put in a safe, separate place so it can't run or cause harm. (b) ***stealthy*** = quiet and hard to notice; secret.

**11.** (½ each) (a) **no** (b) **yes** (c) **yes** (d) **yes**.

**12.** (½ each) (a) **ReadRight Viewer before 8.2** (b) **remote attackers** (c) **execute arbitrary code** (d) **via a crafted PDF file**.

**13.** (½ each) (a) **over the network** (b) **no login / no privileges needed** (c) **a user must do something** (e.g. open a file or click a link) (d) **high impact on confidentiality**: the attacker could read a lot of secret data.

### Part C (6 marks)

**14. (a)** (2 marks: 1 for *affected* + correct reason; 1 for fix, workaround and urgency)
> ***Affected: YES** (we run 6.4.0; range 6.0 **through** 6.4.0). **Fix:** upgrade to 6.4.1. **Workaround:** none. **Urgent: yes, high**: internet-facing remote access, MFA bypass, CVSS 8.8; not exploited **yet**.*

**14. (b)** Example (about 75 words):
> *Priya, we're affected by a new weakness in Helmsby, the system that staff use to work from home. It could let an attacker get past the second login step (MFA) without logging in. There's no evidence that anyone is using it yet, and there's no workaround, so the only fix is to update. We're going to update tonight, in the normal maintenance window, and I'll confirm by 9 a.m. tomorrow.*

Check the marking points: **1** most important thing first (*we're affected*); **1** correct facts (affected; fix 6.4.1, or "update"; no workaround; not exploited **yet**); **1** plain English (*the second login step*, not *bypass MFA via...*); **1** grammar, small words and a careful promise (*I'll confirm by...*).

**Total: ____ / 24.** × 20 ÷ 24 = ____ / 20. Write it in [PROGRESS.md](../PROGRESS.md).
