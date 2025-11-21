# crew/agents/voice_agent.py
import os, tempfile
from pathlib import Path

def _pyttsx3_tts(text, out):
    try:
        import pyttsx3
    except Exception:
        return None
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.save_to_file(text, out)
    engine.runAndWait()
    return out if Path(out).exists() else None

def _gtts_tts(text, out, lang="en"):
    try:
        from gtts import gTTS
    except Exception:
        return None
    t = gTTS(text=text, lang=lang)
    t.save(out)
    return out if Path(out).exists() else None

def generate_audio(text, prefer_offline=True, lang="en"):
    tmp = tempfile.gettempdir()
    out = os.path.join(tmp, f"photo_story_{abs(hash(text))%10**8}.mp3")
    if prefer_offline:
        r = _pyttsx3_tts(text, out)
        if r:
            return r
    # fallback
    r = _gtts_tts(text, out, lang=lang)
    return r
