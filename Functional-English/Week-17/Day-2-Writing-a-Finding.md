# English Week 17, Day 2: Writing a Finding: Precise, Proportionate, Actionable

**Type:** Lecture
**Time:** about 1 hour 20 minutes
**You need:** your English notebook, your vocabulary notebook, Week 14's bug report notes, and two highlighters

---

## Yesterday, today, tomorrow

- **Yesterday:** the structure of a security report, its **two readers**, and the **executive summary**: the verdict, the top risks in business terms, the recommendations with costs, and the decision. The "so what" chain, risk statements, and numbers. Priya: *"Boards approve money, not technology."*
- **Today:** **the finding**: the building block of every security report. Its parts (title, severity, description, impact, evidence, recommendation), the difference between what you **observed** and what you **infer**, **proportionate** severity, and recommendations that someone can actually carry out.
- **Tomorrow:** **workshop**: you'll write one complete finding, for both readers.

## Our story: Critical (English, Chapter 82)

On Thursday morning, the external penetration test report arrived from **Calderbrook Security**, the company Northstar had hired to test the new customer portal. Thirty-one pages. Priya forwarded it to the SOC and to Dan's team at 08:40, with one line: *Please review. Board pack closes Monday.*

At 08:55, Dan arrived at the SOC, holding his laptop open in front of him like a tray, and put it down on Bilal's desk.

"Finding one," he said. "Read it."

> ***CPT-01: Critical: Unauthorised access to all customer data***
> *The customer portal is critically vulnerable to an Insecure Direct Object Reference (IDOR). Attackers can trivially access all customer data by manipulating the company ID parameter. This represents a complete compromise of the confidentiality of the application and must be remediated immediately.*

"**Critical**," said Dan. His voice was very calm, which was worse than shouting. "**All** customer data. **Complete** compromise. **Trivially.** This goes to the board on Monday. With my name on the code."

Bilal read it twice. Then he scrolled down to the **evidence** section, which was on page 14.

The evidence was a request and a response. The tester had logged in with a customer test account, gone to the *My company contacts* page, and changed `company_id=1042` to `company_id=1041` in the request. The response showed another company's contacts: names, job titles, work email addresses and phone numbers.

He read it again, slowly, the way he'd read the Talvik advisory.

"Dan," he said. "Did they get anything else? Orders? Invoices? Passwords?"

Dan scrolled. "No. Just the contacts endpoint. They tested the others: orders, invoices, documents. All returned *403 Forbidden*. It's on page 15."

"And they needed to be logged in? With a real customer account?"

"Yes."

"So it isn't *all customer data*," said Bilal. "It's **contact details**, of other customers' staff, if you already have a customer account. That's serious. People's names and emails, for phishing. But it's not *a complete compromise of confidentiality*." He pointed at the screen. "The **evidence** says one thing. The **title** says something much bigger."

Dan looked at him for a long moment. "So it's not critical?"

"I don't know yet. That's Calderbrook's call, on their scale. But the words have to match what they **found**." He pulled his keyboard towards him. "And it's not about you. It's about one missing check in one endpoint. The finding should say that."

Marta, who had been listening from the next desk, rolled her chair over. "Write to Calderbrook," she said. "Politely. Don't argue. Ask questions. Let the evidence do the arguing."

Bilal wrote the email in fifteen minutes. Marta changed two words. It said:

> *Thank you for the report. Before it goes to our board on Monday, could you help us understand CPT-01? The evidence on page 14 shows access to contact details (names, job titles, emails, phone numbers) through the contacts endpoint, and page 15 shows that the orders, invoices and documents endpoints returned 403. Could you confirm whether any data other than contact details was accessible? If not, could the title and impact be updated to reflect this, and could you confirm whether the Critical rating still applies on your scale?*

Calderbrook replied at 14:10. The tester, who was called Tom, apologised. He'd written the title before he'd finished testing the other endpoints, and hadn't gone back to change it.

The revised finding arrived at 16:30:

> ***CPT-01: High: Customer users can view other customers' contact details by changing the company ID***

Dan read it at Bilal's desk. Then he went back to his own desk, and fixed the endpoint in forty minutes. At 17:20, he came back and put a cup of tea on Bilal's desk, which he'd never done before.

"For the record," said Dan, "I'd have rated it High too."

"For the record," said Bilal, "you'd have rated it Medium."

Dan almost laughed. "Medium," he agreed, and went home.

> **Big question for you:** Calderbrook's original finding was **technically** based on a real vulnerability, but its words were much bigger than its evidence. What do you think happens to a security team's credibility when it uses words like *critical, complete* and *trivially* for things that aren't? And what happens to a **developer's** willingness to fix things?

---

## Today's goals

By the end of today, you will be able to:

1. Name the parts of a **finding**, and explain what each part is for.
2. Write a **finding title** that states the problem, the location and the impact.
3. Distinguish **observed** facts from **inferred** risk, and choose verbs that show which is which.
4. Write **impact** that is honest and **proportionate**: neither exaggerated nor understated.
5. Justify a **severity** rating with evidence and conditions.
6. Write **recommendations** that are specific, actionable and prioritised.

---

## Part 1: The anatomy of a finding

A **finding** is one problem, written up completely. In a security report, each finding usually has the same parts, often as a table or a fixed set of headings.

| Part | What it says | Main reader |
|---|---|---|
| **ID** | a short reference: *CPT-01*, *Q2-F03* | both |
| **Title** | the problem in one line: what, where, impact | both |
| **Severity** (and **basis**) | *Critical / High / Medium / Low / Informational*, and **why** | both |
| **Status** | *Open / In progress / Fixed / Accepted* | both |
| **Affected asset(s)** | system, URL, version, component | engineer |
| **Description** | what's wrong, and **why** (the cause) | engineer |
| **Impact** | what an attacker **could** do, and what it would mean for the business | **both** |
| **Likelihood / conditions** | what an attacker needs: access, skill, user action | both |
| **Evidence** | what you **observed**: steps, requests, screenshots (redacted) | engineer |
| **Recommendation** | what to do: specific, actionable, prioritised | **both** |
| **References** | CWE, OWASP, vendor advisories | engineer |

**A finding is a bug report (Week 14) with three extra things:** a **severity** that's justified against a scale, an **impact** written for the business as well as the engineer, and a **recommendation** that tells someone what to do.

---

## Part 2: The title

The title is the most-read line of any finding. In the summary table, it may be the **only** line the executive reads.

> **Formula:** *[Who] can [do what] [to what] [by / because of how]*
> or *[Vulnerability type] in [component] allows [who] to [impact]*

| ❌ Weak title | Why | ✅ Better |
|---|---|---|
| *IDOR* | the type only; no location or impact | *Customer users can view other customers' contact details by changing the company ID* |
| *Critical: unauthorised access to all customer data* | bigger than the evidence | *Customer portal: contacts endpoint does not check company ownership* |
| *Weak passwords* | vague | *Password policy allows 6-character passwords with no complexity on the HR system* |
| *Outdated software!!!* | vague, emotional | *VPN gateway runs Talvik 7.2.3, which has a known critical authentication bypass* |
| *Security misconfiguration* | a category, not a finding | *Admin interface of FS-02 is reachable from the guest Wi-Fi network* |

**Title rules:**
- **Specific:** which system, which function, which data.
- **The impact or the cause**, not just the category.
- **Proportionate:** no word in the title that the evidence doesn't support (*all, complete, any, full*).
- **No emotion:** no *!!!*, no capitals for emphasis, no *very*.
- **Sentence case**, not Title Case For Every Word.

---

## Part 3: Observed vs inferred: verbs that tell the truth

A finding contains two kinds of statements:

- **Observed** (what you **saw** and can **prove**): *The tester changed the company ID and received another company's contacts.*
- **Inferred** (what you **think could** happen, based on what you saw): *An attacker could use these details to send targeted phishing emails.*

Both are valuable. But the reader must always be able to tell **which is which**. Your verbs do this.

| Strength | Verbs and phrases | Use for |
|---|---|---|
| **Proven** | *confirmed, demonstrated, was able to, observed, retrieved, accessed* | what you actually did and saw |
| **Strongly supported** | *indicates, shows, is consistent with* | evidence that points clearly one way |
| **Possible** | *could, may, might, it is possible that, would allow* | the inferred risk |
| **Suspected, not tested** | *appears to, is likely to, was not tested, could not be confirmed* | what you didn't (or couldn't) check |

> ✅ *The tester **was able to** retrieve the contact details of another company's users (see Evidence 1). An attacker with a customer account **could** use this to collect names and email addresses for targeted phishing. Other endpoints (orders, invoices, documents) **were tested** and **returned** "403 Forbidden".*

> ❌ *Attackers **can trivially access all** customer data.* (*can* = proven? *trivially* = opinion; *all* = not supported.)

### Words to avoid (or to use only when they're literally true)

| Avoid | Why | Instead |
|---|---|---|
| *trivially, easily, simply* | opinion; often patronising to the developer | describe the **conditions**: *requires only a customer account and a web browser* |
| *all, any, every, complete, full* | usually bigger than the evidence | *the contact details of other customers' users* |
| *hackers* | informal; dramatic | *an attacker, an unauthenticated user, a customer user* |
| *critically vulnerable, extremely dangerous* | the severity rating already says this | let the rating and the impact speak |
| *must be remediated immediately* (in every finding) | if everything is urgent, nothing is | match urgency to severity and give a timeframe |
| *the developer failed to...* | blame | *the endpoint does not check...* |

**Understatement is dangerous too.** *A minor issue was noted with the contacts endpoint* hides a real risk. If a reader could be harmed by your finding being ignored, your words must make that clear.

---

## Part 4: Impact and severity

### Writing impact

Impact has **two layers** (yesterday's two readers):

1. **Technical impact** (for the engineer): what an attacker could do in the system. *Read the contact records of any other customer company by changing the company ID.*
2. **Business impact** (for the executive): what it would mean. *Exposure of personal data of customers' staff, which would be a reportable breach under UK GDPR and could damage customer trust.*

Use the **"so what" chain** from yesterday, and stop at the **last link that's true**.

### Severity: justify it

A severity rating is only useful if the reader can see **why**. State the **basis**: the scale, and the main factors.

> ***Severity: High.** Basis: Northstar risk scale. The flaw exposes personal data of other customers (impact: significant). It requires a valid customer account, which around 1,400 users have (likelihood: possible). It does not expose orders, invoices or passwords.*

**Factors that usually raise severity:** no login needed; reachable from the internet; sensitive or regulated data; many records; easy to automate; already exploited in the wild.

**Factors that usually lower severity:** login or special access needed; internal network only; limited or low-sensitivity data; requires the victim to do something; strong compensating controls (monitoring, rate limiting).

> **Remember Week 9:** *severity ≠ risk*, and a general score like CVSS isn't the same as the risk **to this organisation**. Many reports give both: the CVSS score (general) and the contextual rating (for us).

---

## Part 5: Recommendations

A recommendation tells someone **what to do**. A good one is:

| Quality | ❌ Weak | ✅ Strong |
|---|---|---|
| **Specific** | *Improve access control.* | *Check, on the server, that the `company_id` in each request matches the company of the logged-in user.* |
| **Actionable** | *Consider security best practice.* | *Apply the same ownership check to every endpoint that takes a `company_id` or similar identifier.* |
| **Prioritised** | (one list of twelve things) | ***Short term (within 7 days):** add the ownership check to the contacts endpoint. **Longer term:** add automated tests for authorisation on all endpoints.* |
| **Addressed to the cause** | *Hide the company ID in the URL.* (hides the symptom) | *Enforce authorisation on the server.* (fixes the cause) |
| **Proportionate** | *Rebuild the portal.* | the smallest change that removes the risk, plus one that prevents it happening again |

### The language of recommendations

| Strength | Wording | Use for |
|---|---|---|
| **Required** | *must, should* (in many reports, *should* is the standard word for a recommendation) | the fix for the finding |
| **Advised** | *we recommend that..., it is recommended that...* | good practice that reduces risk |
| **Optional** | *consider, may wish to* | extra improvements |

**Grammar note:** *We recommend that the team **add** an ownership check* (the base form, without *-s*, is formal and correct). *We recommend **adding** an ownership check* is also correct and simpler. ❌ *We recommend to add...* is a common mistake.

**Short-term and long-term.** Many good findings give two levels:
- **Short term (mitigation):** reduce the risk now. *Disable the contacts endpoint until it's fixed* or *add the check to this endpoint.*
- **Long term (root cause):** stop it happening again. *Add authorisation tests to the development process.*

---

## Part 6: A complete model finding

> **CPT-01: Customer users can view other customers' contact details by changing the company ID**
>
> **Severity:** High *(Northstar risk scale; CVSS 6.5)*
> **Status:** Fixed (25 June 2026); re-test planned
> **Affected asset:** Customer portal 2.1.0, `GET /api/contacts?company_id=<id>`
>
> **Description**
> The contacts endpoint returns the contact list for the company ID given in the request. It does not check that this ID matches the company of the logged-in user. Company IDs are sequential numbers, so other valid IDs are easy to guess.
>
> **Impact**
> Any logged-in customer user could view the names, job titles, work email addresses and phone numbers of other customer companies' staff. An attacker with a customer account could collect these details to send convincing, targeted phishing emails that appear to come from Northstar. This would be a personal data breach under UK GDPR and could damage customers' trust in Northstar.
> Orders, invoices, documents and passwords were **not** exposed: these endpoints were tested and returned "403 Forbidden".
>
> **Evidence**
> 1. Logged in as the test user `cust-test-1042` (company 1042).
> 2. Requested `GET /api/contacts?company_id=1041`.
> 3. The response contained 14 contact records belonging to company 1041 (screenshot 1, personal data redacted).
> Repeated for companies 1040 and 1039, with the same result.
>
> **Recommendation**
> - **Short term (completed):** check on the server that `company_id` matches the logged-in user's company, and return "403 Forbidden" if it doesn't.
> - **Long term:** apply the same check to every endpoint that accepts a company, user or document ID, and add automated authorisation tests to the release process.
>
> **References:** OWASP Top 10: A01 Broken Access Control; CWE-639.

Notice: the **title** matches the evidence. The **impact** says what was exposed **and** what wasn't. The **verbs** separate observed (*returned, contained, were tested*) from inferred (*could, would*). The **recommendation** fixes the cause, in two levels. And there's no blame, no *trivially*, no *all*.

---

## Summary (read twice)

- **A finding:** ID, title, severity (+ basis), status, affected asset, description (cause), impact (technical + business), conditions, evidence, recommendation, references. A bug report + justified severity + business impact + recommendation.
- **Title:** *who can do what, to what, how*: specific, proportionate, no emotion. No *all / complete / any* unless proven.
- **Observed vs inferred:** *confirmed, was able to, observed* vs *could, may, would allow* vs *appears to, was not tested*. The reader must always know which is which.
- **Avoid:** *trivially, easily, hackers, critically vulnerable, the developer failed to*. **Don't understate** either.
- **Impact:** technical + business; stop at the last true link. **Severity:** give the **basis** (scale + factors).
- **Recommendations:** specific, actionable, prioritised, at the **cause**, proportionate; **short term + long term**. *We recommend adding / that the team add* (not *recommend to add*).

---

## Checklist: tick when done

- [ ] Can name all the parts of a finding, and say which reader each is for.
- [ ] Rewrote five weak finding titles using the formula.
- [ ] Sorted ten sentences from a real report into observed, inferred and not tested.
- [ ] Removed every exaggeration from one paragraph, without understating the risk.
- [ ] Wrote a severity statement with a basis.
- [ ] Wrote a short-term and a long-term recommendation for one vulnerability.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write the evidence first, then the title.** Calderbrook's tester wrote the title before he'd finished testing, and never went back. Do it the other way round: write the evidence (what you did, what you saw), then the impact (what it means), and **only then** the title and severity. Then read the title next to the evidence and ask: *does every word in the title appear, or follow directly from, the evidence?* If not, change the title, not the evidence.

## Study tip

**Collect findings from public reports.** Some organisations and security firms publish sample or redacted penetration test reports. Find two. Copy three finding titles you think are excellent into your phrase bank, and rewrite one you think is weak. Notice the verbs: *was able to*, *could*, *it was not possible to confirm*. These are the verbs you'll use for the rest of your career.

---

## Revision questions

1. Name **eight** parts of a finding. Which **three** does a finding have that a bug report usually doesn't?
2. Rewrite these titles: (a) *SQL injection* (b) *CRITICAL: total compromise of HR system* (c) *Misconfiguration*.
3. Observed, inferred, or not tested? (a) *The tester retrieved 14 contact records.* (b) *An attacker could use these details for phishing.* (c) *It appears that the same flaw affects the mobile app, but this was not in scope.*
4. Remove the exaggeration, without understating: *Hackers can trivially take over any account on the system.* (Evidence: the tester reset one test user's password using a predictable reset link.)
5. Name three factors that **raise** severity and three that **lower** it.
6. Make this recommendation specific and prioritised: *Improve password security.*
7. Correct: *We recommend to enable MFA on all admin accounts.*

## Homework

1. **Two titles.** For each of the bugs in Week 14 (NorthShare and the expenses app), write a **finding title** using today's formula.
2. **The verbs.** Take the NorthShare bug report you wrote in Week 14. Underline every verb that describes what you did or saw (observed) in one colour, and every verb of possibility (inferred) in another. Is the difference clear to a reader?
3. **One recommendation, two levels.** For the Mersey Print & Copy email compromise (Week 16), write a short-term and a long-term recommendation **for Northstar**.

---

## Connections: how today links to everything else

- **Week 9:** CVSS, severity and risk.
- **Week 11:** cause, condition, effect, fix: the skeleton of every finding; honest passive.
- **Week 14:** bug reports and responsible disclosure: steps, evidence, neutral tone, *about the code, not the coder*.
- **Week 15:** keeping the certainty; observed vs claimed.
- **Yesterday:** two readers, the "so what" chain, risk statements.
- **Tomorrow:** workshop: write one complete finding.
- **Week 18:** academic hedging: *may, suggests, is likely to*, used in essays.

## End of English, Chapter 82

That evening, Bilal received an email from an address he didn't know.

> *Subject: CPT-01: thank you*
> *Hi Bilal, I'm the tester who wrote the Northstar report. Your colleague Marta gave me your address. I wanted to say thank you for your email this morning, and for how you wrote it. You were right, and you could have made me look bad in front of your board, but you asked questions instead. I've been doing this for four years, and I think I've been writing my titles first and my evidence second the whole time. I'm changing that. — Tom (Calderbrook Security)*

Bilal read it twice. Then he forwarded it to Marta with no message, the way he'd once sent her his first 20/20.

She replied a minute later.

> *Let the evidence do the arguing. It's the same in English as in security. M.*

---

## A word for you before you sleep

Today you learned to write the most important unit of a security report: one finding, complete. A title that's exactly as big as the evidence. Verbs that tell the reader what you saw and what you only think could happen. Impact for both readers. A severity they can check. And a recommendation that someone can carry out on Monday morning. Precision isn't coldness: it's respect, for the reader who has to decide and the developer who has to fix it. Tomorrow you'll write one of your own.

---

## Notes (hard words explained)

- **Finding:** (in an audit or test report) one issue that was found, written up with its evidence, impact and recommendation.
- **Penetration test (pen test):** an authorised, simulated attack on a system to find weaknesses before real attackers do.
- **Board pack:** the set of documents sent to board members before a board meeting.
- **IDOR (insecure direct object reference):** a vulnerability where a user can access other users' data by changing an identifier (like an ID number) in a request.
- **Endpoint:** (here) a specific address in an API that accepts requests and returns data.
- **Proportionate:** the right size or strength for the situation; not too much and not too little.
- **Infer / inference:** to reach a conclusion from evidence, without seeing it directly.
- **Credibility:** the quality of being believed and trusted.
- **Compensating control:** a security measure that reduces the risk from a weakness, without fixing the weakness itself.
- **Mitigation:** an action that reduces the risk or impact of a problem.
- **Root cause:** the underlying reason a problem happened, which must be fixed to stop it happening again.
- **UK GDPR:** the UK's main law on personal data. A **personal data breach** may have to be reported to the ICO.
- **Patronising:** speaking to someone as if they were less intelligent than you.
