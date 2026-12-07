# Experimental: Lectures to Slides and Videos

This folder is a **test**. It turns a written lecture into slides and a video that teaches like a real class.
Every tool here is **free**.

## What is inside

| Lecture | Slides | Video | Version |
|---|---|---|---|
| ICT Week 1, Day 1: What Is a Computer? | [PDF](lectures/ICT-W01-D1-What-Is-a-Computer/slides.pdf) · [PPTX](lectures/ICT-W01-D1-What-Is-a-Computer/slides.pptx) | [video.mp4](lectures/ICT-W01-D1-What-Is-a-Computer/video.mp4) · [subtitles](lectures/ICT-W01-D1-What-Is-a-Computer/captions.srt) | **v2, all features** (about 10 min) |
| Thinking Room Week 1, Day 1: Are You Dreaming Right Now? | [PDF](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/slides.pdf) · [PPTX](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/slides.pptx) | [video.mp4](lectures/Thinking-Room-W01-D1-Are-You-Dreaming/video.mp4) | v1, simple (4.5 min) |

### What the v2 video has

| Feature | How it is made |
|---|---|
| Realistic pictures (Baba and his sheep, the bag of stones, the family by the fire, a cook, an ATM) | made with Canva AI, slow zoom in the video |
| Animations: title, Baba's bag counting sheep, Input → Process → Output, data → information | [Manim](https://www.manim.community), code in `animations/` |
| List lines appear one by one, when the voice says them | Marp + Playwright screenshots |
| Progress bar at the bottom of each slide | added while drawing the slides |
| Teacher voice, plus different voices for Baba and Zarak | [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (offline) |
| Hard words also said in Urdu, shown in Urdu script | Kokoro Hindi/Urdu voice; Edge gives a real Urdu voice |
| Subtitles on screen, and a `captions.srt` file | made from the voice timings |
| Soft rabab-like music under the story slides | made by the script itself (no music files, no copyright) |
| "Pause the video now" countdown screens | FFmpeg |

The pictures in this test are the small Canva previews, made bigger, so they look a little soft.
To use sharp ones: open the Canva design, download the pictures as JPG, and replace the files in
`lectures/ICT-W01-D1-What-Is-a-Computer/img/` with the same names. Then run the script again.

## Folder layout

```text
Experimental/
├── README.md
├── theme/buner.css             slide colours and sizes (classes: lead, story, think, photo, split)
├── animations/ict_w01_d1.py    Manim animations for ICT Week 1 Day 1
├── pipeline/
│   ├── make_lecture.py         the script: slides.md -> PDF, PPTX, captions.srt, video.mp4
│   ├── get_models.py           downloads the free voice model (about 120 MB, one time)
│   └── requirements.txt
└── lectures/<lecture-name>/
    ├── slides.md               the ONLY file you write by hand
    ├── img/                    pictures used by the slides
    ├── slides.pdf, slides.pptx made by the script
    ├── narration.txt           made by the script (who says what, slide by slide)
    ├── captions.srt            made by the script
    └── video.mp4               made by the script
```

## How to write a slide

A slide is normal Markdown. `---` on its own line starts a new slide.
What the voices say goes inside `<!-- ... -->`. Each line can start with a keyword:

| Line in the comment | What happens |
|---|---|
| `A normal sentence.` | the teacher says it |
| `baba: When I was young...` | Baba says it (also `zarak:`, `laila:`, `shahzeb:`) |
| `urdu: ڈیٹا یعنی کچی معلومات = डेटा यानी कच्ची मालूमात` | an Urdu line: the subtitle shows the Urdu script, the voice reads the Devanagari |
| `next` | the next `*` list line appears on the slide |
| `anim: BagOfStones` | this slide plays that Manim animation (a class in `animations/*.py`) |
| `pause: 10` | after this slide, a 10-second "Pause the video now" countdown |

Example:

```markdown
---

## Computers in Pakistan

* **Banks:** ATMs, JazzCash, Easypaisa
* **Hospitals:** patient records, X-ray

<!--
Where are computers used in Pakistan? Everywhere.
next
In banks: ATMs, and mobile apps like JazzCash and Easypaisa.
next
In hospitals: patient records and X-ray machines.
-->
```

Slide styles (put the line at the top of a slide):

- `<!-- _class: lead -->` green title slide (music plays)
- `<!-- _class: story -->` dark story slide (music plays)
- `<!-- _class: think -->` blue "Pause and think" slide
- `<!-- _class: photo story -->` with `![bg](img/x.jpg)` and a `<div class="panel">`: full picture with text on a dark panel
- `<!-- _class: split -->` with `![bg right:42%](img/x.jpg)`: picture on the right

Tip: if the voice says a name wrong, spell it the way it sounds in the comment only (for example `Day-kart` for Descartes).

## Setup (one time)

### Windows

1. Install **Python 3.11+** from python.org (tick "Add Python to PATH").
2. Install **Node.js LTS** from nodejs.org.
3. Install **FFmpeg**: in PowerShell run `winget install Gyan.FFmpeg`, then open a new PowerShell.
4. Manim needs nothing else on Windows (it uses the fonts you have).
5. In PowerShell, inside the `Experimental` folder:

```powershell
npm install -g @marp-team/marp-cli
pip install -r pipeline\requirements.txt
playwright install chromium
python pipeline\get_models.py
```

### Linux

```bash
sudo apt install ffmpeg nodejs npm libpango1.0-dev libcairo2-dev pkg-config fonts-noto-core
npm install -g @marp-team/marp-cli
pip install -r pipeline/requirements.txt
playwright install chromium
python3 pipeline/get_models.py
```

## Make a video

```bash
python pipeline/make_lecture.py lectures/ICT-W01-D1-What-Is-a-Computer
```

It takes about 10 minutes for a 20-slide lecture on a normal laptop.

| Option | What it does |
|---|---|
| `--engine edge` | Microsoft voices instead: Indian-English teacher, **Pakistani Urdu** voice for Baba and for the Urdu lines (free, needs internet). Change the voices at the top of `make_lecture.py` (`EDGE_VOICES`) |
| `--no-video` | only make the PDF and PPTX (fast) |
| `--no-subtitles` | no subtitles burned into the picture (`captions.srt` is still made) |
| `--no-music` | no background music |

Voices are set at the top of `make_lecture.py` (`KOKORO_VOICES`). For example, change the teacher to
`bm_george` for a British man, or `af_heart` for an American woman.

## Size

The v2 video is about 10 minutes and 16 MB. That is fine for a few videos in git. For a whole semester,
upload the videos to **YouTube (unlisted)** with `captions.srt`, and keep only `slides.md` and `img/` in the repo.

## Known limits of this test

- The voices are AI. They are clear but sometimes read a word strangely. Fix it by changing the spelling in the narration.
- Kokoro has no Urdu voice, so Urdu lines use its Hindi voice reading Devanagari (Hindi and Urdu sound almost the same when spoken). With `--engine edge`, a real Urdu voice (`ur-PK-AsadNeural`) reads the Urdu script.
- Kokoro has no Pakistani-English accent. `--engine edge` is the way to get a South-Asian accent.
- The Edge option was not tested on the machine that made this video, because that machine could not reach Microsoft's voice service.
- No AI makes the moving characters. The movement comes from Manim drawings and the slow zoom on pictures.
