# Experimental: Lectures to Slides and Videos

This folder is a **test**. It takes a written lecture (Markdown) and makes:

1. **Slides** (PDF and PowerPoint) with **Marp**
2. A **voice** that reads the lecture, with a free offline AI voice (**Kokoro**)
3. A **video** (MP4): each slide stays on screen while the voice talks, joined with **FFmpeg**

Every tool here is **free and open source**. Nothing needs a paid account.

## What is inside

| Lecture | Slides | Video | Length |
|---|---|---|---|
| ICT Week 1, Day 1: What Is a Computer? | [PDF](lectures/ICT-W01-D1-What-Is-a-Computer/slides.pdf) · [PPTX](lectures/ICT-W01-D1-What-Is-a-Computer/slides.pptx) | [video.mp4](lectures/ICT-W01-D1-What-Is-a-Computer/video.mp4) | about 9 min |
| Thinking Room Week 1, Day 1: Are You Dreaming Right Now? | [PDF](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/slides.pdf) · [PPTX](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/slides.pptx) | [video.mp4](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/video.mp4) | about 4.5 min |

Source lectures: `Semester-1/01-Intro-to-ICT/Week-01/Day-1-What-Is-a-Computer.md` and
`Semester-1/06-Thinking-Room/Week-01/Day-1-Are-You-Dreaming-Right-Now.md` in
[Comptuer-Science-UOB](https://github.com/0x14117/Comptuer-Science-UOB) (branch `semester-1-start`).

```text
Experimental/
├── README.md
├── theme/buner.css            slide colours and font sizes (one theme for all lectures)
├── pipeline/
│   ├── make_lecture.py        the script: slides.md -> PDF, PPTX, narration.txt, video.mp4
│   ├── get_models.py          downloads the free voice model (about 120 MB, one time)
│   └── requirements.txt
└── lectures/<lecture-name>/
    ├── slides.md              the ONLY file you write by hand
    ├── slides.pdf             made by the script
    ├── slides.pptx            made by the script (narration is in the speaker notes)
    ├── narration.txt          made by the script (what the voice says, slide by slide)
    └── video.mp4              made by the script
```

## How one slide looks in `slides.md`

A slide is normal Markdown. The words inside `<!-- ... -->` are **what the voice says** for that slide.
`---` on its own line starts a new slide.

```markdown
---

## Garbage in, garbage out

A computer is **fast** and **exact**.
But it is **not clever by itself**.

<!--
A computer is very fast and very exact. But it is not clever by itself.
If the recipe is wrong, the biryani is wrong.
-->
```

Special slide styles (put the line at the top of a slide):

- `<!-- _class: lead -->` green title slide
- `<!-- _class: story -->` dark "story" slide (Zarak, Baba, the fire)
- `<!-- _class: think -->` blue "Pause and think" slide

Tip: if the voice says a name wrong, spell it the way it sounds **in the comment only**
(for example `Day-kart` for Descartes). The slide can keep the real spelling.

## Setup (one time)

### Windows

1. Install **Python 3.11+** from python.org (tick "Add Python to PATH").
2. Install **Node.js LTS** from nodejs.org.
3. Install **FFmpeg**: open PowerShell and run `winget install Gyan.FFmpeg`, then close and open PowerShell again.
4. Install **Google Chrome** or **Microsoft Edge** (Marp uses it to draw the slides).
5. In PowerShell, inside the `Experimental` folder:

```powershell
npm install -g @marp-team/marp-cli
pip install -r pipeline\requirements.txt
python pipeline\get_models.py
```

### Linux / macOS

```bash
sudo apt install ffmpeg nodejs npm        # macOS: brew install ffmpeg node
npm install -g @marp-team/marp-cli
pip install -r pipeline/requirements.txt
python3 pipeline/get_models.py
```

## Make a video

```bash
python pipeline/make_lecture.py lectures/ICT-W01-D1-What-Is-a-Computer
```

It takes about 3 to 6 minutes on a normal laptop. Useful options:

| Option | What it does |
|---|---|
| `--voice am_michael` | Kokoro voice. Try `af_heart` (woman, US), `bm_george` (man, UK), `bf_emma` (woman, UK) |
| `--speed 0.9` | 1.0 is normal. 0.85 is slower, good for a learner |
| `--no-video` | only make the PDF and PPTX (fast) |
| `--engine edge` | use Microsoft Edge online voices instead (free, needs internet) |
| `--engine piper --piper-model voice.onnx` | use a Piper voice (free, offline, very fast). Voices: huggingface.co/rhasspy/piper-voices |

If Marp cannot find a browser on Linux, set `CHROME_PATH` to your Chrome or Chromium file.

## Make a new lecture

1. Make a new folder in `lectures/`, for example `lectures/ICT-W01-D2-Parts-Mouse-Keyboard/`.
2. Copy `slides.md` from another lecture into it, and change the slides and the `<!-- -->` narration.
   Keep each slide short: one idea, big words. Put the long explaining in the narration.
3. Run `make_lecture.py` on the folder.

Claude can write the `slides.md` for any lecture in the course, because the lectures are already in Markdown.

## Size

Each video is about 3 to 6 MB (720p, still slides, low bitrate), so they are kept in git as normal files.
For a full semester (hundreds of videos) it is better to upload them to **YouTube (unlisted)** or to
**GitHub Releases**, and keep only `slides.md` in the repo.

## Free tools you can add later

| Tool | What it does | Notes |
|---|---|---|
| [Marp](https://marp.app) | Markdown to slides (PDF, PPTX, HTML) | used here; also a VS Code extension with live preview |
| [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) | natural AI voice, offline | used here (Apache 2.0) |
| [FFmpeg](https://ffmpeg.org) | joins pictures and sound into video | used here |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | fast offline voice, many languages | built into the script |
| [edge-tts](https://github.com/rany2/edge-tts) | Microsoft online voices, free | built into the script; has Urdu voices (`ur-PK-AsadNeural`) |
| [Manim](https://www.manim.community) | animated maths and diagrams (like 3Blue1Brown) | good next step for Calculus and Statistics |
| [Slidev](https://sli.dev) / [reveal.js](https://revealjs.com) | web slides with animation | for slides on a website |
| [Remotion](https://www.remotion.dev) | videos made with code (React) | free for individuals |
| [OBS Studio](https://obsproject.com) | record the screen | for lab videos: show the real clicks in Windows and Python |

## Known limits of this test

- The voice is AI. It is clear, but sometimes it reads a word or a number strangely. Fix it by changing the spelling in the narration.
- The video shows still slides (with a soft fade). No moving animation yet. Manim is the next step for that.
- The Piper and Edge voice options were not tested on the machine that made these videos (its network blocked their download). Kokoro was used for both videos.
