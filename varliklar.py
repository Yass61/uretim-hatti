"""Söz kartlarının kalıcı kütüphanesi: arka planlar (Gemini, bir kez) ve ezgiler (Lyria 3 Clip, 30 sn, bir kez).

python3 varliklar.py arkaplan   → varliklar/arkaplan/NN.jpg  (~0,05 USD/görsel)
python3 varliklar.py ezgi       → varliklar/ezgi/NN.mp3      (~0,04 USD/ezgi)
Var olan dosyaya dokunmaz; yalnız eksikleri üretir.
"""
from __future__ import annotations

import base64
import io
import os
import sys
import time

import requests
from PIL import Image

ORTAK = ("Vertical 9:16 interior photograph, warm late-afternoon sunlight from a small window casting a soft rectangular "
         "light patch and a window-frame shadow on a plain warm plaster wall, calm, quiet, contemplative, empty, "
         "lots of plain wall space in the center for text, shallow depth of field, film photography, no people, "
         "no faces, no human figures, no hands, no writing, no letters, no calligraphy, no text, no Arabic script")
ARKAPLAN = [
    "A dark red hand-knotted Anatolian kilim hanging on the left side of the wall, ochre plaster wall.",
    "A brass Ottoman oil lantern on a low wooden shelf at the bottom left, amber plaster wall.",
    "A folded prayer rug and a wooden rahle book stand with a closed leather book at the bottom, honey-colored wall.",
    "A clay water jug and a string of wooden prayer beads on a stone niche at the bottom right, sand-colored wall.",
    "Sheer linen curtain edge on the right, a single dried rose in a small glass at the bottom, cream plaster wall.",
    "An old carved wooden window shutter half open on the left, dust motes floating in the sunbeam, ochre wall.",
    "A dark blue and red kilim folded on a low wooden bench at the bottom, warm terracotta plaster wall.",
    "A small copper incense burner with a thin curl of smoke at the bottom left, deep golden wall at dusk.",
    "Mud-brick wall with a lattice window shadow pattern, a reed mat on the floor at the bottom, evening amber light.",
    "A hanging wool kilim with geometric patterns on the right edge, a brass candle holder below, warm beige wall.",
]
EZGI = [
    "Slow solo Turkish ney flute improvisation (taksim) in makam Hicaz, soft reverb, meditative, no percussion",
    "Gentle oud and ney duet in makam Uşşak, slow tempo, warm and contemplative, very soft frame drum",
    "Solo kanun zither with soft ney background, makam Rast, calm, spacious, no percussion",
    "Ambient drone with distant ney melody, makam Segah, sacred and peaceful, slow",
    "Slow tanbur and ney, makam Hüzzam, deep and reflective, sparse, soft reverb",
    "Soft oud arpeggios and quiet kudüm heartbeat, makam Nihavend, gentle and warm",
    "Solo ney long tones over a soft string drone, makam Saba, melancholic and tender",
    "Kemençe and ney call and response, makam Hicazkar, slow, meditative",
    "Soft daf heartbeat under a slow ney melody, Sufi meditative atmosphere, makam Rast",
    "Gentle kanun and oud, makam Kürdi, calm evening mood, slow, no vocals",
    "Very soft ney and cello-like drone, makam Uşşak, peaceful, spacious reverb",
    "Slow solo oud taksim in makam Hicaz, intimate, close and warm sound",
]
SON = ", traditional Turkish Sufi music, instrumental only, no vocals, no singing, no lyrics, 30 seconds, smooth ending"


def anahtar() -> str:
    a = os.environ.get("GEMINI_GORSEL_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not a:
        raise SystemExit("Gemini anahtarı yok")
    return a


def arkaplanlar(klasor="varliklar/arkaplan") -> None:
    import gorsel
    os.makedirs(klasor, exist_ok=True)
    for i, istem in enumerate(ARKAPLAN, 1):
        yol = os.path.join(klasor, f"{i:02d}.jpg")
        if os.path.exists(yol):
            continue
        veri = gorsel._gemini("gemini-nano-banana-2.1", istem + " " + ORTAK, 100 + i)
        im = Image.open(io.BytesIO(veri)).convert("RGB")
        o = max(1080 / im.width, 1920 / im.height)
        im = im.resize((round(im.width * o), round(im.height * o)), Image.LANCZOS)
        x, y = (im.width - 1080) // 2, (im.height - 1920) // 2
        im.crop((x, y, x + 1080, y + 1920)).save(yol, quality=90)
        print("arka plan:", yol)


def ezgiler(klasor="varliklar/ezgi") -> None:
    os.makedirs(klasor, exist_ok=True)
    for i, istem in enumerate(EZGI, 1):
        yol = os.path.join(klasor, f"{i:02d}.mp3")
        if os.path.exists(yol):
            continue
        for deneme in range(3):
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/interactions",
                              headers={"x-goog-api-key": anahtar(), "Content-Type": "application/json"},
                              json={"model": "lyria-3-clip-preview", "input": istem + SON}, timeout=300)
            if r.status_code < 400:
                ses = [c.get("data") for s in r.json().get("steps", []) if s.get("type") == "model_output"
                       for c in s.get("content", []) if c.get("type") == "audio"]
                if ses and ses[0]:
                    open(yol, "wb").write(base64.b64decode(ses[0]))
                    print("ezgi:", yol)
                    break
            print(f"ezgi {i} deneme {deneme + 1}: {r.status_code} {r.text[:200]}")
            time.sleep(10)


if __name__ == "__main__":
    {"arkaplan": arkaplanlar, "ezgi": ezgiler}[sys.argv[1]]()
