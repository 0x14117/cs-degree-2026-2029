#!/usr/bin/env python3
"""Download the free Kokoro voice model (about 120 MB) into Experimental/models/."""
import urllib.request
from pathlib import Path

BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = ["kokoro-v1.0.int8.onnx", "voices-v1.0.bin"]
dest = Path(__file__).resolve().parent.parent / "models"
dest.mkdir(exist_ok=True)
for name in FILES:
    out = dest / name
    if out.exists():
        print(f"already have {name}")
        continue
    print(f"downloading {name} ...")
    urllib.request.urlretrieve(BASE + name, out)
print(f"done: {dest}")
