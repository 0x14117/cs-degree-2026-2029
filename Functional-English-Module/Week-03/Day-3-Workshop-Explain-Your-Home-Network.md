# English Week 3, Day 3: Workshop: Explain Your Home Network

**Type:** Workshop (read, correct, draw, write, speak)
**Time:** about 1 hour 20 minutes
**You need:** your English notebook, a pencil, a pen of a different colour, a timer, your phone (to record yourself), your computer (to look at your own network)

---

## Yesterday, today, tomorrow

- **Yesterday:** the **present continuous** (*Someone **is scanning** the VPN*): now, temporary, changes. **State verbs** (*know, need, contain*) without *-ing*. Live updates in an incident. Priya: *"Exactly what I needed."*
- **Today:** the workshop. You explain how a home network **works** (present simple) and what is **happening** on it now (present continuous), to someone who is **not** technical.
- **Tomorrow:** 20 practice exercises.

## Our story: The house chat (English, Chapter 13)

Bilal lived in a student house in Kensington with three other people. Jake, from Manchester, studied History and played video games until 3 a.m. Lin, from Shanghai, studied Engineering and was the only one who ever cleaned the kitchen. Femi, from Lagos, studied Business, and had opinions about everything.

On Friday evening, the house group chat exploded.

> **Jake:** *wifi is DEAD again 😡 cant even load youtube*
> **Femi:** *Also some websites don't open at all. I'm trying to open my bank's website and it just says "can't connect". Bilal, is this your Raspberry Pie thing??*
> **Lin:** *It's slow for me too. I have a deadline at midnight.*
> **Femi:** *Bilal???*

Bilal was on the bus. He opened the router app on his phone. In ten seconds he could see everything: Jake's PlayStation was downloading an 85 GB game update. That was why the Wi-Fi was slow. And Femi's bank website? He checked the Pi-hole log. Pi-hole was blocking one of the bank's tracking domains, and the bank's website didn't work without it.

He knew exactly what was happening. Now he had to explain it, in English, to three people who didn't know what DNS was, and one of whom was angry.

He typed fast:

> *The wifi is not dead. Jake playstation downloading 85GB update, it is using all the bandwith. The Pi-hole is block a domain from the bank. The pi-hole work like DNS, it is checking each domain and it is blocking the bad ones but sometime it is blocking good one also. I am fixing now.*

He looked at it. Then he deleted it. *Too fast. Too technical. Wrong tenses.* Femi would ask what *bandwidth* was. Jake would ask what *DNS* was. And nobody would understand the most important thing: *it's not broken, and I'm fixing it.*

He started again, slowly. And this time, he thought about the two tenses: what the network **always does**, and what is **happening now**.

> **Big question for you:** Bilal understood the problem in ten seconds. Explaining it took him much longer. Why is it often harder to **explain** something than to **understand** it? And who is responsible when an explanation fails: the expert who explained, or the person who didn't understand?

---

## How to work today

1. Do the five tasks **in order**.
2. Write in your English notebook or a document. Leave a blank line under every sentence.
3. Use a **different colour** to check.
4. Check Tasks 1 and 2 with [Answers.md](Answers.md), section **Day 3: Workshop**.
5. Mark yourself honestly at the end.

---

## Task 1: Read and label (10 minutes)

Here is a short help page from an internet provider. Read it twice.

> ### How your home network works
>
> **(1)** Your router **is** the centre of your home network. **(2)** It **connects** to the internet through a cable from the street, and it **creates** a wireless network (Wi-Fi) for your devices. **(3)** When you **open** a website, your device **sends** a request to the router. **(4)** The router **forwards** the request to the internet, and then **sends** the answer back to your device. **(5)** All your devices **share** the same connection. **(6)** So if one device **uses** a lot of it, the others **become** slower.
>
> ### Why is my internet slow right now?
>
> **(7)** If your internet **is running** slowly at the moment, check what your devices **are doing**. **(8)** Maybe someone **is downloading** a large file, or a games console **is installing** an update. **(9)** Your router app **shows** which devices **are using** the most data right now. **(10)** Usually, the problem **disappears** when the download **finishes**.

Answer in your notebook:

(a) Make two lists: all the verbs in the **present simple**, and all the verbs in the **present continuous**.
(b) Look at your lists. Which part of the page (the first or the second) uses more present simple? Why?
(c) Find **three** verbs with the third-person **-s**. What is the subject of each?
(d) Sentence 6 starts with ***So***. What does it show: a reason, a result, or a contrast?
(e) Find a sentence that has **both** tenses in it. Explain why each tense is used.
(f) The page never uses the word *bandwidth*. What simple words does it use instead?

---

## Task 2: Fix Bilal's first draft (15 minutes)

Here is Bilal's first draft again:

> *The wifi is not dead. Jake playstation downloading 85GB update, it is using all the bandwith. The Pi-hole is block a domain from the bank. The pi-hole work like DNS, it is checking each domain and it is blocking the bad ones but sometime it is blocking good one also. I am fixing now.*

Rewrite it as **6 to 9 clear sentences** for his housemates. Fix:

- **Tenses:** what the Pi-hole **always does** → present simple. What is happening **now** → present continuous.
- **Missing parts:** *Jake playstation downloading* (missing *'s* and *is*); *is block* (missing *-ing*); *work* (missing *-s*); *sometime* (→ *sometimes*); *good one* (→ *good ones*).
- **Comma splices:** cut them into separate sentences.
- **Spelling and names:** *wifi* → *Wi-Fi*; *bandwith* → *bandwidth*; *pi-hole* → *Pi-hole*; *Playstation* → *PlayStation*.
- **Jargon[N1]:** your readers don't know *DNS*, *domain* or *bandwidth*. Explain them in simple words, or use simpler words.
- **The most important thing first** (Priya's rule): *The Wi-Fi isn't broken.*

---

## Task 3: Draw your network (15 minutes)

Now it's **your** home network (or your student house, your hostel, your family's house).

1. **Draw** a simple diagram on paper. Put the **internet** at the top, your **router** in the middle, and your **devices** around it: laptops, phones, TV, games console, smart speakers, printer, Raspberry Pi... Draw lines for Wi-Fi and cables.
2. **Check real details** on your computer, if you can:
   - On Windows, open a terminal and run `ipconfig`. Find your IP address and your **default gateway** (that's your router).
   - Run `ping 8.8.8.8`. Does it work? How many milliseconds?
3. **Make notes** under these headings:

| Heading | Your notes |
|---|---|
| **The router** | Who provides your internet? Where is the router? Does it have a name or model? |
| **Devices** | How many? Which ones? Which use the most data? |
| **How it works** | What happens when you open a website? (Use Task 1 as a model.) |
| **Security** | Is the Wi-Fi password strong? Is the router password changed? Is the router updated? |
| **Now** | What is happening on the network **right now** or **this week**? (Someone downloading? Something slow? Something new?) |

---

## Task 4: Write your explanation (20 minutes)

Write an explanation of your home network for a **non-technical** person: a family member, a housemate, a friend who studies History.

**Part A: How it works** (present simple)
- **6 to 8 sentences.**
- Use at least **three** sequence words (*First, Then, When, If, So, Finally*).
- Use at least **five** process verbs (*connect, send, forward, share, block, check, store...*).
- Explain at least **one** technical word in simple English (for example: *The router is the box that...*).

**Part B: What is happening now** (present continuous)
- **3 to 4 sentences.**
- Describe what is happening on your network **now** or **this week**. If nothing interesting is happening, imagine something (a big download, a new device, a slow connection).
- Use at least **one** state verb correctly (*know, need, seem, belong, want...*).

**Check it:**
- [ ] Present simple for how it **always** works; present continuous for **now**.
- [ ] Every *it / the router / the laptop* + present simple verb has its **-s**.
- [ ] No *am/is/are* missing before *-ing* verbs; no *-ing* missing after *am/is/are*.
- [ ] No state verbs with *-ing* (*is containing, am knowing*).
- [ ] No jargon without an explanation.
- [ ] No fragments, no run-ons, no comma splices.

---

## Task 5: Explain it out loud (20 minutes)

1. **Use your diagram**, not your text. Explain your network out loud, as if to a non-technical friend. Point at the diagram as you talk. Aim for **90 seconds**.
2. **Record it.** Listen back, and check:
   - Did you use the present simple for how it works, and the present continuous for now?
   - Can you hear your **-s** endings (*connects, sends, forwards, uses*)?
   - Did you use any jargon without explaining it?
   - Would your friend understand it?
3. **Bonus: live narration.** Open a terminal and run `ping 8.8.8.8` or `tracert google.com`. While it runs, narrate what is happening: *"Right now, my computer is sending small packets to Google's DNS server. The server is answering in about 20 milliseconds..."* Record this too.
4. **Record the explanation again**, with one thing better.

Write in [PROGRESS.md](../PROGRESS.md), "My recordings": *Week 3, My home network, 90 seconds, one thing to improve: ....*

---

## Workshop self-mark (out of 10)

| Area | 0 | 1 | 2 |
|---|---|---|---|
| **Tenses** | often wrong | 1 or 2 mistakes | simple for "always", continuous for "now", all correct |
| **-s and -ing forms** | many mistakes | 1 to 3 mistakes | all correct |
| **Clear for non-technical readers** | full of jargon | some jargon unexplained | every technical word explained or avoided |
| **Process** | no order, no sequence words | some order | clear steps, 3+ sequence words, 5+ process verbs |
| **Speaking** | did not record | recorded once | recorded twice, second one better, used the diagram |

**My mark: ____ / 10.** Write it in PROGRESS.md.

---

## Checklist: tick when done

- [ ] Task 1: read the help page and answered (a) to (f).
- [ ] Task 2: rewrote Bilal's message.
- [ ] Task 3: drew my network and made notes (and ran `ipconfig` and `ping`, if I could).
- [ ] Task 4: wrote Part A (how it works) and Part B (what's happening now), and checked them.
- [ ] Task 5: explained my network out loud with the diagram, and recorded it twice.
- [ ] Marked myself and wrote my mark in PROGRESS.md.
- [ ] Added new mistakes to my "My mistakes" page.

## Skill tip

**The "History student" test.** When you explain something technical, imagine a smart friend who studies History (or Business, or Art). They are clever, but they don't know your words. Every time you use a technical word, ask: *would they know this?* If not, explain it in one short phrase: *the router (the box that connects your house to the internet)*. You'll use this skill all your career: with managers, clients, users and juries.

## Study tip

**Use diagrams to plan writing.** Before you write any explanation, draw it first: boxes and arrows. Then write **one sentence for each arrow**. A diagram shows you the order of the steps, and it shows you if a step is missing. Many good technical writers do this.

---

## Connections: how today links to everything else

- **Days 1 and 2:** present simple (how it works) and present continuous (what's happening now). Today, both together.
- **4301COMP (Computer Systems Architecture)** and networking modules: describing how data moves between devices.
- **Week 20 (presentations):** explaining tech to non-technical people. Today was your first practice: analogies, no jargon, diagrams.
- **Week 17 (security reports):** the executive summary is written for non-technical readers. The "History student" test is exactly what you need.
- **Python Module:** later, you can write a small Python script that pings a list of devices on your network and prints which ones are up. You'll describe it in the present simple: *The script **pings** each device and **prints** the result.*

## End of English, Chapter 13

Bilal's second message took him twelve minutes to write, on a bus in the rain. It was the longest twelve minutes of his week.

> *The Wi-Fi isn't broken. Here's what's happening.*
>
> *We all share one internet connection. It's like a water pipe: if one person uses a lot of water, everyone else gets less. Right now, Jake's PlayStation is downloading an 85 GB game update, so it's using most of the connection. That's why everything is slow. It should finish in about 40 minutes.*
>
> *Femi, your bank problem is different. My Raspberry Pi (the Pi-hole) blocks adverts and tracking websites for the whole house. It usually works well, but it sometimes blocks a website that we need. Right now, it's blocking a website that your bank needs, so your bank's page doesn't load. I'm unblocking it from my phone now. Try again in one minute.*
>
> *Lin, good luck with the deadline! Jake, could you pause the download until midnight, for Lin? 🙏*

He pressed Send. Then he unblocked the bank's domain on his phone.

One minute later:

> **Femi:** *It works!! You're a genius. Sorry for shouting 😅*
> **Jake:** *paused. sorry Lin!! didnt know it was my ps5 lol*
> **Lin:** *Thank you both!! 🙏🙏 I can upload now*
> **Femi:** *Also the water pipe thing was actually really clear. Can you explain crypto to me like that one day?*

Bilal laughed, alone on the bus, and an old man looked at him strangely.

That night, he copied the water pipe sentence into his notebook: *It's like a water pipe: if one person uses a lot of water, everyone else gets less.* Next to it, he wrote: **analogy**[N2]. He'd looked it up. A comparison that explains something difficult with something everyone already knows.

He decided to collect them.

---

## A word for you before you sleep

Today you explained something technical to people who aren't technical, and that is one of the most valuable skills in cyber security. Users, managers, clients and courts will all need you to explain things simply. The grammar helped: the present simple for how things work, the present continuous for what's happening now. But the real secret was something else: thinking about **who** is reading. Tomorrow: practice.

---

## Notes (hard words explained)

- **[N1] Jargon:** special technical words that people outside a job or subject don't understand. *Bandwidth, DNS, latency* are jargon to most people.
- **[N2] Analogy:** a comparison that explains something difficult by showing how it is like something simple and familiar. *Bandwidth is like a water pipe.* Say *a-NAL-o-jee*.
