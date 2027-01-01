"""İki karakteri TEK istekte karşılıklı konuşturur (Gemini çok konuşmacılı okuma); replikler ayrı ayrı üretilince kasıntı oluyordu (02.01.2027).
  python3 anime/konusma.py <liste.json> <çıkış klasörü>
Liste: konusma {ad: {model, sesler {Kişi: ses}, sahne, replik [[Kişi, metin]]}}, uzak {ad: https adresi (yalnız kendi vidIQ seslerimiz)}."""
import base64, json, os, re, subprocess, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from okunus import okunus
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); hata = 0
def mp3(veri, y):
    bic = [] if veri[:4] == b"RIFF" or veri[:3] == b"ID3" or veri[:2] == b"\xff\xfb" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", *bic, "-i", "-", "-af", "silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-ac", "1", "-b:a", "160k", y], input=veri, check=True)
for ad, d in L.get("konusma", {}).items():
    y = f"{K}/{ad}-butun.mp3"
    if os.path.exists(y): continue
    istem = (d.get("sahne", "") + "\n\n" + "\n".join(f"{k}: {okunus(m)}" for k, m in d["replik"])).strip()
    ses = [{"speaker": k, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}} for k, v in d["sesler"].items()]
    r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{d['model']}:generateContent", params={"key": os.environ.get("GEMINI_GORSEL_API_KEY") or os.environ["GEMINI_API_KEY"]}, timeout=300,
                      json={"contents": [{"parts": [{"text": istem}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": ses}} if len(ses) == 2 else {"voiceConfig": ses[0]["voiceConfig"]}}})
    if r.status_code != 200: print("HATA", ad, r.status_code, r.text[:200]); hata += 1; continue
    try: mp3(base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]), y); print("tamam", ad)
    except (KeyError, IndexError) as h: print("HATA", ad, repr(h)); hata += 1
for ad, u in L.get("uzak", {}).items():
    if not re.fullmatch(r"https://assets\.vidiq\.com/voiceovers/[A-Za-z0-9/_-]+\.mp3", u): sys.exit("adres biçimi")
    if not os.path.exists(f"{K}/{ad}-butun.mp3"): mp3(requests.get(u, timeout=120).content, f"{K}/{ad}-butun.mp3"); print("tamam", ad)
sys.exit(1 if hata and not os.listdir(K) else 0)
