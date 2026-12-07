#!/usr/bin/env python3
"""
make_lecture.py - turn one Marp slide file into slides (PDF, PPTX) and a narrated MP4.

How it works
  1. Marp turns slides.md into slides.pdf, slides.pptx and one PNG picture per slide.
  2. The narration for each slide is the HTML comment <!-- ... --> on that slide
     (Marp also puts these comments into the PPTX as speaker notes).
  3. A free, offline text-to-speech voice reads each slide's narration into a WAV file.
  4. FFmpeg shows each picture for as long as its audio lasts, then joins all the
     pieces into video.mp4.

Usage
  python make_lecture.py ../lectures/ICT-W01-D1-What-Is-a-Computer
  python make_lecture.py ../lectures/ICT-W01-D1-What-Is-a-Computer --voice am_michael --speed 0.9
  python make_lecture.py <folder> --engine piper --piper-model en_US-lessac-medium.onnx
  python make_lecture.py <folder> --no-video          # slides only

See ../README.md for setup on Windows and Linux.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEME = HERE.parent / "theme" / "buner.css"
DEFAULT_MODELS = HERE.parent / "models"

# Marp directives that look like comments but are not narration.
DIRECTIVE = re.compile(
    r"^\s*_?(theme|class|paginate|header|footer|size|style|backgroundColor|"
    r"backgroundImage|backgroundPosition|backgroundRepeat|backgroundSize|color|"
    r"headingDivider|math|marp)\s*:",
    re.IGNORECASE,
)
COMMENT = re.compile(r"<!--(.*?)-->", re.DOTALL)
FENCE = re.compile(r"^(```|~~~)")


def log(msg: str) -> None:
    print(f"[make_lecture] {msg}", flush=True)


def run(cmd: list[str], **kw) -> None:
    log(" ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True, **kw)


# ---------------------------------------------------------------- 1. parse slides
def split_slides(md: str) -> list[str]:
    """Split a Marp file into slides the same way Marp does (on '---' lines)."""
    lines = md.splitlines()
    # Skip YAML front matter.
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


def narration_for(slide: str) -> str:
    parts = []
    for c in COMMENT.findall(slide):
        text = c.strip()
        if not text or DIRECTIVE.match(text):
            continue
        parts.append(text)
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


# ---------------------------------------------------------------- 2. Marp
def marp_cmd() -> list[str]:
    if shutil.which("marp"):
        return ["marp"]
    npx = shutil.which("npx") or shutil.which("npx.cmd")
    if npx:
        return [npx, "--yes", "@marp-team/marp-cli@latest"]
    sys.exit("Marp is not installed. Run:  npm install -g @marp-team/marp-cli")


def build_slides(folder: Path, work: Path) -> list[Path]:
    src = folder / "slides.md"
    base = marp_cmd() + ["--theme-set", str(THEME), "--html", "--allow-local-files"]
    run(base + [str(src), "--pdf", "-o", str(folder / "slides.pdf")])
    run(base + [str(src), "--pptx", "-o", str(folder / "slides.pptx")])
    run(base + [str(src), "--images", "png", "-o", str(work / "slide.png")])
    pngs = sorted(work.glob("slide.*.png"))
    if not pngs:
        sys.exit("Marp made no PNG images.")
    return pngs


# ---------------------------------------------------------------- 3. text to speech
class Kokoro:
    """Kokoro-82M via kokoro-onnx. Free (Apache 2.0), offline, natural voices."""

    def __init__(self, models: Path, voice: str, speed: float):
        from kokoro_onnx import Kokoro as K  # pip install kokoro-onnx soundfile
        model = models / "kokoro-v1.0.int8.onnx"
        if not model.exists():
            model = models / "kokoro-v1.0.onnx"
        voices = models / "voices-v1.0.bin"
        if not model.exists() or not voices.exists():
            sys.exit(f"Kokoro model files not found in {models}. See README, step 2.")
        self.k, self.voice, self.speed = K(str(model), str(voices)), voice, speed

    def say(self, text: str, out: Path) -> None:
        import soundfile as sf
        samples, rate = self.k.create(text, voice=self.voice, speed=self.speed, lang="en-us")
        sf.write(str(out), samples, rate)


class Piper:
    """Piper TTS. Free (MIT), offline, very fast, a little robotic."""

    def __init__(self, model: Path, speed: float):
        if not model or not Path(model).exists():
            sys.exit("Give --piper-model path/to/voice.onnx (see README).")
        self.model, self.length = str(model), 1.0 / speed

    def say(self, text: str, out: Path) -> None:
        run([sys.executable, "-m", "piper", "-m", self.model, "-f", str(out),
             "--length-scale", f"{self.length:.2f}"], input=text.encode())


class EdgeTTS:
    """Microsoft Edge online voices via edge-tts. Free, needs internet."""

    def __init__(self, voice: str, speed: float):
        self.voice = voice if "-" in voice else "en-US-AndrewNeural"
        pct = round((speed - 1.0) * 100)
        self.rate = f"{pct:+d}%"

    def say(self, text: str, out: Path) -> None:
        mp3 = out.with_suffix(".mp3")
        run([sys.executable, "-m", "edge_tts", "--voice", self.voice, f"--rate={self.rate}",
             "--text", text, "--write-media", str(mp3)])
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), str(out)])


def silent_wav(out: Path, seconds: float, rate: int = 24000) -> None:
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\x00\x00" * int(rate * seconds))


# ---------------------------------------------------------------- 4. video
def make_clip(png: Path, wav: Path, out: Path, pad: float, fade: float) -> None:
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(wav)]).decode().strip())
    total = dur + pad
    vf = (f"scale=1280:720,format=yuv420p,"
          f"fade=t=in:st=0:d={fade},fade=t=out:st={max(total - fade, 0):.2f}:d={fade}")
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-loop", "1", "-framerate", "24", "-i", str(png),
         "-i", str(wav),
         "-filter_complex", f"[1:a]apad=pad_dur={pad},aresample=44100[a]",
         "-map", "0:v", "-map", "[a]", "-vf", vf,
         "-t", f"{total:.2f}",
         "-c:v", "libx264", "-tune", "stillimage", "-preset", "medium", "-crf", "28",
         "-r", "24", "-c:a", "aac", "-b:a", "64k", "-ac", "1",
         str(out)])


def join_clips(clips: list[Path], out: Path) -> None:
    lst = clips[0].parent / "clips.txt"
    lst.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
         "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)])


# ---------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=Path, help="lecture folder that holds slides.md")
    ap.add_argument("--engine", choices=["kokoro", "piper", "edge"], default="kokoro")
    ap.add_argument("--voice", default="am_michael",
                    help="Kokoro voice (am_michael, af_heart, bm_george ...) or Edge voice name")
    ap.add_argument("--speed", type=float, default=0.9, help="1.0 = normal, 0.9 = a little slower")
    ap.add_argument("--models", type=Path, default=DEFAULT_MODELS, help="folder with Kokoro model files")
    ap.add_argument("--piper-model", type=Path, help="Piper voice .onnx file")
    ap.add_argument("--pad", type=float, default=0.8, help="seconds of quiet after each slide")
    ap.add_argument("--no-video", action="store_true", help="only make PDF and PPTX")
    ap.add_argument("--keep-work", action="store_true", help="keep the temp folder (PNGs, WAVs)")
    args = ap.parse_args()

    folder = args.folder.resolve()
    md = (folder / "slides.md").read_text(encoding="utf-8")
    slides = split_slides(md)
    texts = [narration_for(s) for s in slides]
    (folder / "narration.txt").write_text(
        "\n\n".join(f"[Slide {i}]\n{t}" for i, t in enumerate(texts, 1)) + "\n", encoding="utf-8")
    log(f"{len(slides)} slides, {sum(len(t.split()) for t in texts)} words of narration")

    work = Path(tempfile.mkdtemp(prefix="lecture_"))
    try:
        pngs = build_slides(folder, work)
        if len(pngs) != len(texts):
            sys.exit(f"Marp made {len(pngs)} slides but I found {len(texts)}. "
                     "Check for a stray '---' line.")
        if args.no_video:
            return

        if args.engine == "kokoro":
            tts = Kokoro(args.models, args.voice, args.speed)
        elif args.engine == "piper":
            tts = Piper(args.piper_model, args.speed)
        else:
            tts = EdgeTTS(args.voice, args.speed)

        clips = []
        for i, (png, text) in enumerate(zip(pngs, texts), 1):
            wav = work / f"audio.{i:03d}.wav"
            if text:
                log(f"voice for slide {i}/{len(texts)}")
                tts.say(text, wav)
            else:
                silent_wav(wav, 3.0)
            clip = work / f"clip.{i:03d}.mp4"
            make_clip(png, wav, clip, pad=args.pad, fade=0.3)
            clips.append(clip)
        join_clips(clips, folder / "video.mp4")
        size = (folder / "video.mp4").stat().st_size / 1e6
        log(f"done: {folder / 'video.mp4'} ({size:.1f} MB)")
    finally:
        if args.keep_work:
            log(f"work files kept in {work}")
        else:
            shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
