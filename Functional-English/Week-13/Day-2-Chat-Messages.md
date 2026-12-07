# English Week 13, Day 2: Chat Messages: Teams, Slack and Incidents

**Type:** Lecture
**Time:** about 1 hour 15 minutes
**You need:** your English notebook, your vocabulary notebook, two pens of different colours, your work or university chat app (Teams, Slack, WhatsApp groups) open, so you can look at your own messages

---

## Yesterday, today, tomorrow

- **Yesterday:** **emails**: subject lines (topic + what you need + when), greetings and closings, the request in the first two lines, polite requests with a reason and a deadline, replies, follow-ups and forwards, and **two Englishes**: *revert*, *do the needful*, *I have a doubt*. Owen did the job in six minutes once he understood what Bilal wanted.
- **Today:** **chat messages**: when to chat, email or call; asking for help so that people **can** help; escalating; saying no; apologising; tone; and how to write in an **incident channel**, when every minute counts.
- **Tomorrow:** the workshop: write an **escalation email** and the **Teams message** that goes with it.

## Our story: Hi (English, Chapter 62)

On Tuesday at 16:40, Bilal saw an alert he didn't like. A laptop in Marketing, MKT-LT-007, had run a PowerShell command that downloaded something from an IP address he didn't recognise. The EDR had blocked the download. But the command had run, and nobody in Marketing should be running PowerShell at all.

Kev was on holiday. Jess was in a meeting. He opened Teams and sent a message to Marta.

> *Hi Marta*

Then he waited for her to reply, the way he'd always done. You don't ask someone a question until they've said hello back. That would be rude.

Marta was in a call. She saw the message at 16:44, four minutes later, and replied:

> *Hi?*

He typed:

> *Are you free?*

At 16:46 she replied:

> *In a call. What's up?*

At 16:47, he finally wrote the thing he had needed to say at 16:40.

> *PowerShell download on MKT-LT-007, EDR blocked it, but the command ran. Should I isolate?*

Her answer came in ten seconds.

> *Yes. Isolate now. Call me in 2 min.*

He isolated the laptop. He called her. It turned out to be nothing serious: a Marketing intern had copied a command from a website to install a font. But afterwards, when the intern had been gently told never to do it again, Marta came to his desk.

"Seven minutes," she said.

"What?"

"From your first *Hi* to the question. Seven minutes. If that had been ransomware, seven minutes is a lot of encrypted files." She sat on the edge of his desk. "I know why you did it. Where you grew up, you don't walk up to someone and start with your question. You greet them. You wait. You ask about their family. It's polite. It's **human**."

"And here it's rude?"

"Here, in chat, it's **slow**. *Hi* on its own makes me stop what I'm doing to say *hi* back, and then I wait, not knowing whether you want to tell me a joke or tell me the building's on fire." She took his keyboard and typed, in the chat window, without sending it:

> *Hi Marta, quick one: PowerShell download on MKT-LT-007 at 16:39. EDR blocked the file, but the command ran. I think I should isolate it. OK to go ahead?*

"Greeting, question, context, and what you think, all in one message," she said. "I can answer that from inside a call, in one word. Still polite. Still human. Just **faster**."

> **Big question for you:** In many cultures, starting a conversation with a question, before any greeting, feels cold or rude. In fast digital workplaces, waiting for a greeting can feel slow, or even selfish, because it takes the other person's time. Can you be warm and fast at the same time? How?

---

## Today's goals

By the end of today, you will be able to:

1. Choose between **chat**, **email** and a **call** for different situations.
2. **Ask for help** in **one** message, with everything the other person needs to answer.
3. **Escalate** clearly: who, what, why now, and what you need.
4. **Say no** politely, with a reason and an alternative.
5. **Apologise** briefly and specifically, and say how you've fixed it.
6. Write clear **incident updates**: facts, actions, the next update time.
7. Control your **tone** in short messages.

---

## Part 1: Chat, email or call?

| Use **chat** (Teams, Slack) when... | Use **email** when... | **Call** (or walk over) when... |
|---|---|---|
| it's quick, and you need an answer soon | it's longer, or needs a record | it's **urgent**: something is happening now |
| it's informal, within your team | it goes outside the company | the chat has gone back and forth more than three or four times |
| you're working together on something live | it's a formal request, decision or approval | it's sensitive, personal or emotional |
| you're in an incident channel | several people need the same information to read later | there might be a misunderstanding, or someone might be upset |

**Chat register:** shorter than email; contractions (*I'm, it's, can't*); no formal greeting or closing needed. But **polite** still matters: *please*, *thanks*, *could you*.

**Threads:** reply **in the thread** (not as a new message in the channel), so that the conversation stays together.

**@mentions:** use *@Owen* when you need a specific person to see it. Don't @ the whole channel (*@channel*, *@everyone*) unless everyone really needs to act now.

---

## Part 2: Asking for help: one message, not four

### Don't send a "naked" *Hi*

A message that says only *Hi* or *Are you there?* forces the other person to stop, reply, and wait. Instead, put **everything** in the first message:

> **Greeting** + **the question** + **context** + **what you've tried / what you think** + **how urgent**

| ❌ Four messages | ✅ One message |
|---|---|
| *Hi Ravi* / *(waits)* / *Are you around?* / *(waits)* / *Quick question* / *(waits)* / *Do you know why the backup failed?* | *Hi Ravi, quick question: last night's FS-02 backup failed at 02:14 with "disk full". I've checked, and there's 40 GB free now. Do you know if anything ran overnight that filled it up? No rush, any time today is fine.* |

### The "good question" template

1. **What** you're trying to do: *I'm trying to check the FS-03 logs for last night's alerts.*
2. **What** happened: *I get "Access denied" when I open the security log.*
3. **What** you've tried: *I've logged out and in again, and Owen gave me access yesterday.*
4. **What** you need: *Could you check whether the permissions have been applied?*
5. **How urgent**: *It's blocking an investigation, so today if possible.*

People help faster when they **don't** have to ask you questions back. In security, they'll often help **more**, too: a clear question shows you've already done the work.

---

## Part 3: Escalating

**Escalating** means passing a problem **up** to someone with more experience or authority, because you can't (or shouldn't) handle it alone. You learned the **rules** for when to escalate in Week 6. Today: **how** to write it.

**The escalation message:** ***who/what*** is affected, ***what you've seen***, ***why you're escalating now***, ***what you've done***, and ***what you need***.

> *@Marta Escalating: possible account compromise. Finance user (FIN-LT-031) logged in from Romania at 14:02, 20 minutes after logging in from Liverpool. Not on holiday, according to HR. MFA was approved on her phone. I've disabled the account and isolated the laptop. I need Tier 2 to check what she accessed. Escalating because it's a Finance account (rule 1).*

**Useful phrases:**
- *I'm escalating this because...*
- *I'm not able to confirm... within 15 minutes, so I'm passing it to Tier 2.*
- *This needs a decision from someone senior: ...*
- *I've done X and Y. I need you to Z.*

⚠️ **Escalating isn't failing.** It's following the rules. Remember Bilal's line in Week 6: *If you're not sure, ask. Nobody will be angry with you for asking.*

---

## Part 4: Saying no politely

At work, you'll often have to say **no**: to requests you can't do, aren't allowed to do, or don't have time for. In British English, a bare *No* sounds very rude. Use the pattern:

> **Soft no** + **reason** + **alternative** (or next step)

| ❌ Too blunt | ❌ Too vague (not clearly a no) | ✅ Clear and polite |
|---|---|---|
| *No. Not allowed.* | *Hmm, I'm not sure, maybe, let me see...* | *I'm afraid I can't whitelist it during an open incident. Once the incident's closed, could you raise a request? I'll prioritise it.* |
| *Can't. Busy.* | *I'll try...* (when you know you can't) | *I can't look at it today: I'm on the FS-03 investigation. Could Jess help? Or I can do it tomorrow morning.* |

**Useful phrases:**
- *I'm afraid I can't..., because...*
- *Unfortunately, that's not something I can approve. You'd need to ask Priya.*
- *Not today, I'm afraid, but I can do it on Thursday.*
- *I'd love to help, but...* (only if it's true!)

**Saying no to a senior person** is hard in any culture. Give the **reason** clearly, and offer the **choice**: *I can do the report or the review by Friday, but not both. Which is more important?*

---

## Part 5: Apologising

A good work apology is **short**, **specific**, and **followed by action**.

> **Own it** (what happened) + **fix** (what you've done) + (if useful) **prevent** (what you'll do differently)

| ❌ | ✅ |
|---|---|
| *Sorry sorry sorry, I'm so stupid, I'm really very sorry, it won't happen again, sorry.* | *Sorry, my mistake: I posted the user's full name in the main channel. I've deleted it and moved the details to the private incident channel.* |
| *We apologise for any inconvenience that may have been caused.* (corporate, evasive: Week 11) | *Sorry for the delay with your access: I sent the request to the wrong team. Owen has it now.* |
| *Sorry but it wasn't my fault, the system...* | *Sorry, I closed your ticket too early. I've reopened it, and I'll only close it once you've confirmed the fix.* |

**Don't over-apologise.** Many learners of English say *sorry* many times in one message. It can make the reader feel they have to comfort **you**. Once is enough, with the fix.

**Don't apologise for asking.** ❌ *Sorry to disturb you, sorry, I know you're busy, sorry, but...* ✅ *Quick question: ...*

---

## Part 6: Writing during an incident

In an incident, the chat channel becomes the **record** of what happened. Managers read it. Later, the post-incident review uses it. Write for that.

### Incident updates: the format

> ***[time] Update #N***
> ***Status:*** *investigating / contained / resolved*
> ***What we know:*** *(facts only: confirmed vs suspected)*
> ***What we're doing:*** *(actions, with owners)*
> ***Next update:*** *(a time)*

> *16:55 Update #1*
> *Status: contained*
> *What we know: MKT-LT-007 ran a PowerShell command at 16:39 that tried to download a file from 203.0.113.88. EDR blocked the file. No other laptops affected so far.*
> *What we're doing: laptop isolated (Bilal, 16:48). Marta is speaking to the user. Checking proxy logs for other connections to 203.0.113.88 (Bilal).*
> *Next update: 17:30, or sooner if anything changes.*

### Incident chat rules

| Rule | Why |
|---|---|
| **One channel** for the incident. | Everything in one place, in order. |
| **Timestamps** for actions (*16:48*). | The record needs exact times (Week 4). |
| ***confirmed*** vs ***suspected*** | Never write a guess as a fact. *Suspected phishing* ≠ *phishing*. |
| **Owners** for actions (*(Bilal)*). | Everyone knows who's doing what. No passive without an owner (Week 11). |
| **Next update time**, and keep it. | People stop asking *Any news?* (Week 6: promise the update, not the fix.) |
| **No blame.** Facts about systems, not judgements about people. | *The command was copied from a website*, not *The stupid intern...* |
| **No secrets in chat**: no passwords, no API keys, no full personal data. | Chat is stored, searched and sometimes leaked. |
| **Short messages; no jokes** until it's over. | Someone may read this channel under stress, or in a review months later. |

---

## Part 7: Tone in short messages

In chat, there's no face and no voice. Short messages can sound much **colder** or **angrier** than you mean.

| Message | How it may sound | Warmer |
|---|---|---|
| *Fine.* | annoyed | *That's fine, thanks!* / *Sounds good.* |
| *OK.* | cold, or annoyed | *OK, thanks* / *Great, thanks* / 👍 |
| *?* | impatient, rude | *Any news on this?* |
| *WHY IS THE VPN DOWN* | shouting (all capitals) | *Is the VPN down? I can't connect.* |
| *As I said before, ...* | irritated | *Just to repeat the key point: ...* |
| *Noted.* | formal, cold | *Thanks, got it.* |

**Reactions:** 👍 usually means *seen and OK*. It's a useful short reply when nothing else is needed. In an incident, prefer a short word (*Done*, *On it*) so that it appears in the record.

**British chat phrases you'll see every day:**
- *No worries* = *you're welcome* / *it's not a problem*
- *Cheers* = *thanks* (informal)
- *Shout if you need anything* = *tell me if you need help*
- *I'll ping you* = *I'll send you a quick message*
- *Can you jump on a call?* = *can we talk now?*
- *Bear with me* = *please wait a moment*
- *Sorry, swamped today* = *I'm very busy*

---

## Summary (read twice)

- **Chat** for quick, live, internal; **email** for longer, formal, external, records; **call** for urgent, sensitive, or after three or four messages back and forth.
- **No naked *Hi*.** One message: greeting + question + context + what you've tried + urgency.
- **Escalate:** what, what you've seen, why now, what you've done, what you need. Escalating isn't failing.
- **Say no:** soft no + reason + alternative. Not bare *No*, not a vague *maybe*.
- **Apologise:** own it + fix + (prevent). Once. Specific. Not corporate.
- **Incident updates:** time, status, what we know (confirmed vs suspected), what we're doing (with owners), next update time. One channel; no blame; no secrets.
- **Tone:** short can sound cold: *Fine.* → *That's fine, thanks!* No capitals for emphasis.

---

## Checklist: tick when done

- [ ] Looked at my last 20 chat messages: did I send any "naked" *Hi*?
- [ ] Rewrote one of my help requests using the five-part template.
- [ ] Wrote one escalation message for an imaginary incident.
- [ ] Wrote two polite *no* messages: one to a colleague and one to a senior person.
- [ ] Wrote one short, specific apology with a fix.
- [ ] Wrote one incident update in the format.
- [ ] Did the revision questions.
- [ ] Added five new words to my vocabulary notebook.

## Skill tip

**Write so that the answer can be one word.** Before you send a question in chat, read it and ask: *Could they answer this with "yes", "no", or one short sentence, even from inside a meeting?* Bilal's *Should I isolate?* could be answered with *Yes*. His *Are you free?* could not, because Marta had no idea why he was asking. The more work you do in your message, the less work the other person has to do, and the faster you get your answer.

## Study tip

**Read your messages as a stranger.** Once a day this week, scroll back through your chat messages and read **three** of them as if you were someone else: someone busy, a bit stressed, who doesn't know what you know. Do they sound cold? Vague? Too long? Rewrite one in your notebook. It takes two minutes, and it's the fastest way to hear your own tone.

---

## Revision questions

1. Chat, email or call? (a) You need a manager's formal approval for a firewall change. (b) A user's account is being used from another country **right now**. (c) You want to ask Kev a quick question about a log format. (d) You and Owen have sent eight messages about a permissions problem, and it's still not fixed.
2. Rewrite as **one** good message: *Hi Jess* / *Are you busy?* / *I have a question* / *The phishing report from Graham, did you check it?*
3. Write an escalation message (3 or 4 lines): a laptop in HR is sending a large amount of data (900 MB) to an unknown IP, and you can't confirm whether it's legitimate.
4. Say no politely, with a reason and an alternative: Dan asks you to turn off EDR on his laptop for an hour because it's slowing down his build.
5. Rewrite this apology: *Very sorry sir, I am extremely sorry for my mistake, I am very very sorry, it was not intentional, sorry.* (You sent a file to the wrong person; you've asked them to delete it.)
6. Make these warmer: (a) *Fine.* (b) *?* (c) *I ALREADY SENT IT.* (d) *Noted.*
7. Write an incident update (Update #2) for the MKT-LT-007 story at 17:30: no other laptops connected to 203.0.113.88; the user copied the command from a website to install a font; the laptop will be re-imaged by IT tomorrow.

## Homework

1. **My message habits.** Look at your last 20 work or university chat messages. Count: naked *Hi*s; messages with all capitals; one-word replies that might sound cold; apologies (how many *sorry*s?). Write the numbers down.
2. **Three templates.** Write your own templates for (a) asking for help, (b) escalating, and (c) an incident update. Save them where you can copy them quickly.
3. **Say it.** Imagine you're phoning Marta during the MKT-LT-007 incident. Say the escalation out loud in 20 seconds: what, what you've done, what you need. Record it.

---

## Connections: how today links to everything else

- **Week 4:** timelines: timestamps in incident updates.
- **Week 6:** escalation rules and careful promises: *Next update: 17:30*.
- **Week 11:** *confirmed* vs *suspected*, no passive without an owner, honest language.
- **Week 12:** BLUF: the question first.
- **Yesterday:** emails. Chat is the fast, short cousin.
- **Tomorrow:** the workshop: an escalation email and the Teams message that goes with it.
- **Week 21:** incident communication: updates for managers, customers and the board.

## End of English, Chapter 62

At 17:30, Bilal posted Update #2 in the incident channel. At 17:31, Priya, who had been reading silently all afternoon, reacted with 👍. At 17:32 she wrote, in the thread:

> *Thanks. Clear updates, on time. Close it when IT has re-imaged the laptop.*

Then, at 17:40, a private message arrived from Dan.

> *hey, random q, could u whitelist my build tool in EDR?? it keeps flagging it and it's driving me mad*

Bilal looked at it. A week ago he would have said *Yes, sure* to be friendly, and then spent an hour finding out that he wasn't allowed to. Or he'd have said nothing, which was worse.

He wrote:

> *Hi Dan, I'm afraid I can't whitelist anything myself: EDR exceptions need Marta's approval. If you raise a request with the tool's name and the file path, I'll make sure she sees it this week. (Sorry: I know it's annoying!)*

Dan replied with a 👍, and then:

> *fair enough. didn't know there was a process tbh. raised it.*

Bilal sat back. A polite no, a reason, an alternative, and a little warmth at the end. Dan wasn't annoyed. He'd simply **done the right thing**, because Bilal had told him what the right thing was.

The last message of the day came from Marta, at 18:05, as she left the building.

> *Hi Bilal. Good work today. That's all. No question. (You see? Sometimes "Hi" is fine.)*

---

## A word for you before you sleep

Today you learned that chat is writing too, even when it feels like talking. The rules are different from email: shorter, faster, less formal. But the core is the same as everything in Part 2: put what matters first, give the reader what they need to act, and choose your tone on purpose. In an incident, these small messages become the record of what happened, and how well your team handled it. Tomorrow: the workshop: an escalation, in an email and in chat.

---

## Notes (hard words explained)

- **Isolate:** (here) to cut a computer off from the network, using the EDR, so that malware can't spread, while analysts can still investigate it.
- **Re-image:** to wipe a computer completely and install a fresh, clean copy of the operating system and software.
- **Whitelist / allowlist:** to add something to a list of things that are allowed, so that a security tool stops blocking or flagging it. (*Allowlist* is now the more common word in many companies.)
- **Tier 2:** the second level of a SOC: more experienced analysts who handle escalated alerts.
- **tbh / q / u:** chat abbreviations for *to be honest*, *question*, *you*. Fine to recognise; don't use them with seniors or in incidents.
