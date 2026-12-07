#!/usr/bin/env python3
"""
make_lecture.py - turn one lecture folder (slides.md) into slides and a narrated, animated video.

What it makes (inside the lecture folder)
  slides.pdf, slides.pptx   the slides (Marp); narration is in the PowerPoint speaker notes
  narration.txt             what the voices say, slide by slide
  captions.srt              subtitles (upload this to YouTube too)
  video.mp4                 the finished video

What goes into the video
  - Slides drawn by Marp, with a progress bar, and list lines that appear one by one
  - Manim animations on slides that say  anim: SceneName
  - Several voices: the teacher, Baba, Laila, Zarak (free offline Kokoro voices)
  - Urdu for hard words (a Hindi/Urdu voice), shown in Urdu script in the subtitles
  - Subtitles burned into the picture
  - Soft rabab-like music under story slides and the title
  - "Pause the video now" countdown screens
  - A slow zoom on photo slides

Narration format: write it inside <!-- --> on each slide, one line per sentence group.
  plain line            the teacher says it
  baba: ...             Baba says it (also laila:, zarak:, shahzeb:)
  urdu: اردو = हिंदी     an Urdu word or phrase: shown in Urdu script, spoken from the Devanagari
  next                  show the next list line (use * bullets on the slide for these)
  anim: SceneName       play this Manim scene (from animations/<file>.py) on this slide
  pause: 10             after this slide, show a 10-second "pause the video now" countdown

Usage
  python make_lecture.py ../lectures/ICT-W01-D1-What-Is-a-Computer
  python make_lecture.py <folder> --engine edge     # Microsoft voices: Pakistani/Indian English, real Urdu
  python make_lecture.py <folder> --no-video        # slides only
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
THEME = ROOT / "theme" / "buner.css"
ANIM_DIR = ROOT / "animations"
DEFAULT_MODELS = ROOT / "models"
W, H, FPS = 1280, 720, 30

# Kokoro voices: (voice, speed, language)
KOKORO_VOICES = {
    "teacher": ("am_michael", 0.92, "en-us"),
    "baba": ("bm_george", 0.80, "en-gb"),
    "laila": ("af_nicole", 0.95, "en-us"),
    "zarak": ("am_puck", 0.95, "en-us"),
    "shahzeb": ("af_sky", 1.0, "en-us"),
    "urdu": ("hm_omega", 0.85, "hi"),
}
# Microsoft Edge voices (need internet): South-Asian English accents and real Urdu
EDGE_VOICES = {
    "teacher": ("en-IN-PrabhatNeural", "-8%"),
    "baba": ("ur-PK-AsadNeural", "-15%"),   # Urdu voice reading English gives a strong local accent
    "laila": ("en-IN-NeerjaNeural", "+0%"),
    "zarak": ("en-IN-PrabhatNeural", "+5%"),
    "shahzeb": ("en-IN-NeerjaNeural", "+10%"),
    "urdu": ("ur-PK-AsadNeural", "-10%"),
}
SPEAKERS = ("baba", "laila", "zarak", "shahzeb", "teacher")
SPEAKER_LABEL = {"baba": "Baba", "laila": "Laila", "zarak": "Zarak", "shahzeb": "Shahzeb"}

DIRECTIVE = re.compile(
    r"^\s*_?(theme|class|paginate|header|footer|size|style|backgroundColor|"
    r"backgroundImage|backgroundPosition|backgroundRepeat|backgroundSize|color|"
    r"headingDivider|math|marp)\s*:", re.IGNORECASE)
COMMENT = re.compile(r"<!--(.*?)-->", re.DOTALL)
FENCE = re.compile(r"^(```|~~~)")
CLASS_RE = re.compile(r"<!--\s*_?class\s*:\s*([\w\s-]+?)\s*-->")


def log(msg: str) -> None:
    print(f"[make_lecture] {msg}", flush=True)


def run(cmd: list, quiet: bool = False, **kw) -> None:
    if not quiet:
        log(" ".join(str(c) for c in cmd)[:200])
    subprocess.run([str(c) for c in cmd], check=True, **kw)


def duration(path: Path) -> float:
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=nw=1:nk=1", str(path)])
    return float(out.decode().strip())


# ====================================================================== parsing
@dataclass
class Line:
    speaker: str   # teacher, baba, urdu, ...
    say: str       # text the voice reads
    show: str      # text shown in subtitles


@dataclass
class Slide:
    index: int
    classes: list[str]
    steps: list[list[Line]] = field(default_factory=lambda: [[]])
    anim: str | None = None
    pause: int = 0
    has_photo: bool = False

    @property
    def lines(self) -> list[Line]:
        return [l for s in self.steps for l in s]


def split_slides(md: str) -> list[str]:
    lines = md.splitlines()
    if lines and lines[0].strip() == "---":
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        lines = lines[end + 1:]
    slides, cur, in_fence = [], [], False
    for line in lines:
        if FENCE.match(line.strip()):
            in_fence = not in_fence
        if not in_fence and line.strip() == "---":
            slides.append("\n".join(cur))
            cur = []
        else:
            cur.append(line)
    slides.append("\n".join(cur))
    return slides


def parse_slide(i: int, src: str) -> Slide:
    classes = []
    for m in CLASS_RE.finditer(src):
        classes += m.group(1).split()
    s = Slide(i, classes, has_photo="![bg" in src)
    for c in COMMENT.findall(src):
        text = c.strip()
        if not text or DIRECTIVE.match(text):
            continue
        para: list[str] = []

        def flush():
            if para:
                t = " ".join(para).strip()
                if t:
                    s.steps[-1].append(Line("teacher", t, t))
                para.clear()

        for raw in text.splitlines():
            ln = raw.strip()
            low = ln.lower()
            if not ln:
                flush()
                continue
            if low == "next":
                flush()
                s.steps.append([])
            elif low.startswith("anim:"):
                flush()
                s.anim = ln.split(":", 1)[1].strip()
            elif low.startswith("pause:"):
                flush()
                s.pause = int(ln.split(":", 1)[1].strip())
            elif low.startswith("urdu:"):
                flush()
                body = ln.split(":", 1)[1].strip()
                shown, _, spoken = body.partition("=")
                s.steps[-1].append(Line("urdu", spoken.strip() or shown.strip(), shown.strip()))
            elif any(low.startswith(sp + ":") for sp in SPEAKERS):
                flush()
                sp, t = ln.split(":", 1)
                sp = sp.strip().lower()
                t = t.strip()
                label = SPEAKER_LABEL.get(sp)
                s.steps[-1].append(Line(sp, t, f"{label}: {t}" if label else t))
            else:
                para.append(ln)
        flush()
    return s


# ====================================================================== Marp + screenshots
def marp_cmd() -> list[str]:
    if shutil.which("marp"):
        return ["marp"]
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    if npx:
        return [npx, "--yes", "@marp-team/marp-cli@latest"]
    sys.exit("Marp is not installed. Run:  npm install -g @marp-team/marp-cli")


def build_marp(folder: Path, work: Path) -> Path:
    src = folder / "slides.md"
    base = marp_cmd() + ["--no-stdin", "--theme-set", str(THEME), "--html", "--allow-local-files"]
    run(base + [src, "--pdf", "-o", folder / "slides.pdf"])
    run(base + [src, "--pptx", "-o", folder / "slides.pptx"])
    html = folder / "_render.html"   # next to slides.md so relative image paths work
    run(base + [src, "--template", "bare", "-o", html])
    return html


SHOT_JS = """
([idx, step, total]) => {
  const svgs = [...document.querySelectorAll('svg[data-marpit-svg]')];
  svgs.forEach((s, i) => { s.style.display = (i === idx) ? 'block' : 'none';
                           s.style.width = '1280px'; s.style.height = '720px'; });
  const secs = [...svgs[idx].querySelectorAll('section')];
  const sec = svgs[idx].querySelector('section[data-marpit-advanced-background="content"]') || secs[0];
  svgs[idx].querySelectorAll('[data-marpit-fragment]').forEach(f => {
    f.style.visibility = (+f.getAttribute('data-marpit-fragment') <= step) ? 'visible' : 'hidden';
  });
  let bar = sec.querySelector('.__progress');
  if (!bar) { bar = document.createElement('div'); bar.className = '__progress'; sec.appendChild(bar); }
  const pct = total > 1 ? (idx / (total - 1)) * 100 : 100;
  bar.style.cssText = 'position:absolute;left:0;bottom:0;height:14px;z-index:10;' +
                      'background:#e0a43a;width:' + pct + '%';
  return svgs[idx].querySelectorAll('[data-marpit-fragment]').length;
}
"""


def screenshot_steps(html: Path, slides: list[Slide], work: Path) -> dict[tuple[int, int], Path]:
    from playwright.sync_api import sync_playwright  # pip install playwright
    shots = {}
    exe = os.environ.get("CHROME_PATH")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H})
        page.goto(html.resolve().as_uri())
        page.add_style_tag(content="html,body{margin:0;padding:0;background:#000;overflow:hidden}"
                                   "svg[data-marpit-svg]{position:absolute;top:0;left:0}")
        page.wait_for_timeout(800)
        n = len(slides)
        for s in slides:
            frags = None
            for k in range(len(s.steps)):
                frags = page.evaluate(SHOT_JS, [s.index, k, n])
                out = work / f"shot.{s.index:03d}.{k:02d}.png"
                page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": W, "height": H})
                shots[(s.index, k)] = out
            if frags is not None and frags != len(s.steps) - 1:
                log(f"note: slide {s.index + 1} has {frags} list lines but {len(s.steps) - 1} 'next' marks")
        browser.close()
    return shots


# ====================================================================== voices
class KokoroTTS:
    def __init__(self, models: Path):
        from kokoro_onnx import Kokoro
        model = models / "kokoro-v1.0.int8.onnx"
        if not model.exists():
            model = models / "kokoro-v1.0.onnx"
        voices = models / "voices-v1.0.bin"
        if not model.exists() or not voices.exists():
            sys.exit(f"Kokoro model files not found in {models}. Run pipeline/get_models.py")
        self.k = Kokoro(str(model), str(voices))

    def say(self, line: Line, out: Path) -> None:
        import soundfile as sf
        voice, speed, lang = KOKORO_VOICES.get(line.speaker, KOKORO_VOICES["teacher"])
        samples, rate = self.k.create(line.say, voice=voice, speed=speed, lang=lang)
        sf.write(str(out), samples, rate)


class EdgeTTS:
    def say(self, line: Line, out: Path) -> None:
        voice, rate = EDGE_VOICES.get(line.speaker, EDGE_VOICES["teacher"])
        text = line.show if line.speaker == "urdu" else line.say   # Edge reads Urdu script itself
        mp3 = out.with_suffix(".mp3")
        run([sys.executable, "-m", "edge_tts", "--voice", voice, f"--rate={rate}",
             "--text", text, "--write-media", mp3], quiet=True)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "24000", "-ac", "1", out], quiet=True)


def silence(out: Path, seconds: float, rate: int = 24000) -> None:
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\x00\x00" * int(rate * seconds))


def join_audio(parts: list[Path], out: Path) -> None:
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
         "-ar", "24000", "-ac", "1", out], quiet=True)


# ====================================================================== music
def make_music(out: Path, seconds: float = 90.0, rate: int = 44100, seed: int = 7) -> None:
    """Soft plucked-string music (Karplus-Strong), pentatonic like a rabab. No samples needed."""
    import numpy as np
    rng = random.Random(seed)
    n = int(seconds * rate)
    mix = np.zeros(n + rate * 4)
    scale = [220.0, 246.94, 277.18, 329.63, 369.99, 440.0, 493.88]  # A major pentatonic-ish
    t = 0.0
    while t < seconds:
        f = rng.choice(scale) * rng.choice([0.5, 1, 1, 1])
        length = int(rate * 2.5)
        period = int(rate / f)
        buf = np.random.default_rng(rng.randint(0, 10**6)).uniform(-1, 1, period)
        y = np.zeros(length)
        for i in range(length):
            y[i] = buf[i % period]
            buf[i % period] = 0.996 * 0.5 * (buf[i % period] + buf[(i + 1) % period])
        start = int(t * rate)
        mix[start:start + length] += y * rng.uniform(0.25, 0.45)
        t += rng.choice([0.5, 0.75, 1.0, 1.0, 1.5])
    drone = 0.06 * np.sin(2 * np.pi * 110 * np.arange(len(mix)) / rate)
    mix = mix + drone
    # simple echo
    d = int(0.33 * rate)
    mix[d:] += 0.35 * mix[:-d]
    mix = mix[:n]
    fade = int(rate * 2)
    mix[:fade] *= np.linspace(0, 1, fade)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix = (mix / (np.abs(mix).max() + 1e-9) * 0.8 * 32767).astype(np.int16)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(mix.tobytes())


# ====================================================================== video pieces
VENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "26", "-pix_fmt", "yuv420p", "-r", str(FPS)]
AENC = ["-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "1"]


def render_anim(scene: str, work: Path) -> Path:
    """Render a Manim scene from any file in animations/ (cached in animations/_cache)."""
    cache = ANIM_DIR / "_cache"
    cache.mkdir(exist_ok=True)
    out = cache / f"{scene}.mp4"
    for src in sorted(ANIM_DIR.glob("*.py")):
        if re.search(rf"^class {re.escape(scene)}\(", src.read_text(encoding="utf-8"), re.M):
            if out.exists() and out.stat().st_mtime > src.stat().st_mtime:
                return out
            manim = shutil.which("manim") or str(Path(sys.executable).with_name("manim"))
            run([manim, "-qm", "--fps", FPS, "-r", f"{W},{H}", "--media_dir", work / "manim",
                 "--disable_caching", src, scene])
            made = next((work / "manim").rglob(f"{scene}.mp4"))
            shutil.copy(made, out)
            return out
    sys.exit(f"Manim scene {scene} not found in {ANIM_DIR}")


def clip_from_steps(images: list[Path], durs: list[float], audio: Path, out: Path,
                    zoom: bool, music: Path | None) -> None:
    total = sum(durs)
    inputs: list = []
    if len(images) == 1 and zoom:
        frames = int(total * FPS) + 1
        vf = (f"[0:v]scale={W * 2}:{H * 2},zoompan=z='1+0.06*on/{frames}':"
              f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
              f"fade=t=in:d=0.3[v]")
        inputs += ["-loop", "1", "-t", f"{total:.3f}", "-i", images[0]]
    else:
        lst = out.with_suffix(".imgs.txt")
        body = "".join(f"file '{p.as_posix()}'\nduration {d:.3f}\n" for p, d in zip(images, durs))
        body += f"file '{images[-1].as_posix()}'\n"
        lst.write_text(body, encoding="utf-8")
        inputs += ["-f", "concat", "-safe", "0", "-i", lst]
        vf = f"[0:v]fps={FPS},scale={W}:{H},format=yuv420p,fade=t=in:d=0.3[v]"
    inputs += ["-i", audio]
    af = "[1:a]aresample=44100[voice]"
    if music:
        inputs += ["-stream_loop", "-1", "-i", music]
        af += (f";[2:a]volume=0.10,afade=t=in:d=1,afade=t=out:st={max(total - 1.2, 0):.2f}:d=1.2[m];"
               f"[voice][m]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        af += ";[voice]anull[a]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", f"{vf};{af}",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", *VENC, *AENC, out], quiet=True)


def clip_from_anim(anim: Path, audio: Path, out: Path, music: Path | None) -> None:
    adur, vdur = duration(audio), duration(anim)
    total = max(adur, vdur + 0.5)
    inputs = ["-i", anim, "-i", audio]
    vf = f"[0:v]fps={FPS},scale={W}:{H},format=yuv420p,tpad=stop_mode=clone:stop_duration={total:.2f}[v]"
    af = f"[1:a]aresample=44100,apad=whole_dur={total:.2f}[voice]"
    if music:
        inputs += ["-stream_loop", "-1", "-i", music]
        af += (f";[2:a]volume=0.10,afade=t=in:d=1,afade=t=out:st={max(total - 1.2, 0):.2f}:d=1.2[m];"
               f"[voice][m]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        af += ";[voice]anull[a]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", f"{vf};{af}",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", *VENC, *AENC, out], quiet=True)
    return total


def find_font(names: list[str]) -> str | None:
    try:
        for n in names:
            p = subprocess.check_output(["fc-match", "-f", "%{file}", n]).decode().strip()
            if p and Path(p).exists():
                return p
    except Exception:
        pass
    for p in ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"]:
        if Path(p).exists():
            return p
    return None


def countdown_clip(still: Path, seconds: int, out: Path, work: Path) -> None:
    font = find_font(["Liberation Sans:bold", "DejaVu Sans:bold", "Arial:bold"])
    ff = f"fontfile='{Path(font).as_posix().replace(':', chr(92) + ':')}':" if font else ""
    vf = (f"[0:v]scale={W}:{H},boxblur=6:1,eq=brightness=-0.25,"
          f"drawbox=x=340:y=180:w=600:h=330:color=0x20232b@0.92:t=fill,"
          f"drawtext={ff}text='Pause the video now':fontcolor=0xf5c46b:fontsize=46:x=(w-tw)/2:y=215,"
          f"drawtext={ff}text='%{{eif\\:{seconds}-t\\:d}}':fontcolor=white:fontsize=130:x=(w-tw)/2:y=285,"
          f"drawtext={ff}text='Think, write, then press play':fontcolor=0xe8efe9:fontsize=30:x=(w-tw)/2:y=445,"
          f"fps={FPS},format=yuv420p,fade=t=in:d=0.3[v]")
    tick = work / "tick.wav"
    if not tick.exists():
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
             "sine=f=880:d=0.06,afade=t=out:d=0.06,apad=whole_dur=1", "-ar", "44100", tick], quiet=True)
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(seconds), "-i", still,
         "-stream_loop", "-1", "-i", tick, "-filter_complex", f"{vf};[1:a]volume=0.25[a]",
         "-map", "[v]", "-map", "[a]", "-t", str(seconds), *VENC, *AENC, out], quiet=True)


def srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunk_caption(text: str, max_words: int = 12) -> list[str]:
    """Split a long line into short caption pieces at sentence ends and commas."""
    parts = re.split(r"(?<=[.!?])\s+", text)
    out = []
    for p in parts:
        words = p.split()
        while len(words) > max_words:
            cut = max_words
            for j in range(max_words, 4, -1):
                if words[j - 1].endswith(","):
                    cut = j
                    break
            out.append(" ".join(words[:cut]))
            words = words[cut:]
        if words:
            out.append(" ".join(words))
    return out


# ====================================================================== main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path)
    ap.add_argument("--engine", choices=["kokoro", "edge"], default="kokoro")
    ap.add_argument("--models", type=Path, default=DEFAULT_MODELS)
    ap.add_argument("--no-video", action="store_true")
    ap.add_argument("--no-subtitles", action="store_true")
    ap.add_argument("--no-music", action="store_true")
    ap.add_argument("--keep-work", action="store_true")
    args = ap.parse_args()

    folder = args.folder.resolve()
    md = (folder / "slides.md").read_text(encoding="utf-8")
    slides = [parse_slide(i, s) for i, s in enumerate(split_slides(md))]
    with open(folder / "narration.txt", "w", encoding="utf-8") as f:
        for s in slides:
            f.write(f"[Slide {s.index + 1}]" + (f"  (animation: {s.anim})" if s.anim else "") + "\n")
            for st_i, st in enumerate(s.steps):
                if st_i:
                    f.write("  -- next line appears --\n")
                for l in st:
                    f.write(f"  {l.speaker}: {l.show}\n")
            f.write("\n")
    log(f"{len(slides)} slides, {sum(len(l.say.split()) for s in slides for l in s.lines)} words")

    work = Path(tempfile.mkdtemp(prefix="lecture_"))
    html = None
    try:
        html = build_marp(folder, work)
        if args.no_video:
            return
        shots = screenshot_steps(html, slides, work)
        tts = KokoroTTS(args.models) if args.engine == "kokoro" else EdgeTTS()
        music = None
        if not args.no_music:
            music = work / "music.wav"
            make_music(music)

        gap = work / "gap.wav"
        silence(gap, 0.35)
        tail = work / "tail.wav"
        silence(tail, 0.9)
        clips, cues, clock = [], [], 0.0
        for s in slides:
            log(f"slide {s.index + 1}/{len(slides)}")
            step_audio, step_durs, local = [], [], 0.0
            for k, step in enumerate(s.steps):
                parts = []
                for j, line in enumerate(step):
                    wav = work / f"v.{s.index:03d}.{k:02d}.{j:02d}.wav"
                    tts.say(line, wav)
                    d = duration(wav)
                    # captions: split long lines, share time by word count
                    pieces = chunk_caption(line.show) if line.speaker != "urdu" else [line.show]
                    words = [max(len(p.split()), 1) for p in pieces]
                    t0 = clock + local
                    for p, wcount in zip(pieces, words):
                        dt = d * wcount / sum(words)
                        cues.append((t0, t0 + dt, p, line.speaker))
                        t0 += dt
                    parts += [wav, gap]
                    local += d + duration(gap)
                if k == len(s.steps) - 1:
                    parts.append(tail)
                    local += duration(tail)
                if not parts:
                    parts = [tail]
                    local += duration(tail)
                sa = work / f"step.{s.index:03d}.{k:02d}.wav"
                join_audio(parts, sa)
                step_audio.append(sa)
                step_durs.append(duration(sa))
            slide_audio = work / f"slide.{s.index:03d}.wav"
            join_audio(step_audio, slide_audio)
            use_music = music if (set(s.classes) & {"story", "lead"}) else None
            clip = work / f"clip.{s.index:03d}.mp4"
            if s.anim:
                clip_from_anim(render_anim(s.anim, work), slide_audio, clip, use_music)
            else:
                imgs = [shots[(s.index, k)] for k in range(len(s.steps))]
                clip_from_steps(imgs, step_durs, slide_audio, clip, zoom=s.has_photo, music=use_music)
            clips.append(clip)
            clock += duration(clip)
            if s.pause:
                cd = work / f"pause.{s.index:03d}.mp4"
                countdown_clip(shots[(s.index, len(s.steps) - 1)], s.pause, cd, work)
                clips.append(cd)
                clock += duration(cd)

        joined = work / "joined.mp4"
        lst = work / "clips.txt"
        lst.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])

        srt = folder / "captions.srt"
        with open(srt, "w", encoding="utf-8") as f:
            for n, (a, b, text, sp) in enumerate(cues, 1):
                f.write(f"{n}\n{srt_time(a)} --> {srt_time(b)}\n{text}\n\n")
        final = folder / "video.mp4"
        if args.no_subtitles:
            shutil.copy(joined, final)
        else:
            shutil.copy(srt, work / "subs.srt")
            style = ("FontName=Liberation Sans,FontSize=20,PrimaryColour=&H00FFFFFF,"
                     "BackColour=&H30000000,BorderStyle=4,Outline=0,Shadow=0,MarginV=34,Bold=1")
            # run from work dir so the subtitles path has no drive letter (Windows-safe)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", joined, "-vf",
                 f"subtitles=subs.srt:force_style='{style}'", *VENC, "-c:a", "copy",
                 "-movflags", "+faststart", final], cwd=work)
        log(f"done: {final} ({final.stat().st_size / 1e6:.1f} MB, {duration(final) / 60:.1f} min)")
    finally:
        if html and html.exists():
            html.unlink()
        if args.keep_work:
            log(f"work files kept in {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
