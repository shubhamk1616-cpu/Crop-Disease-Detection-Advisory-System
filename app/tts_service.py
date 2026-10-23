"""
Text-To-Speech (TTS) Service Module
Generates audio files for disease diagnosis & advisory instructions in English & Hindi (हिंदी).
"""

import os

TRY_GTTS = True
try:
    from gtts import gTTS
except ImportError:
    TRY_GTTS = False

CACHE_DIR = os.path.join(os.path.dirname(__file__), "..", "static", "tts_cache")
os.makedirs(CACHE_DIR, exist_ok=True)

# Restrict language map strictly to English and Hindi
LANG_MAP = {
    "en": "en",
    "hi": "hi"
}

def generate_speech_audio(text: str, lang: str = "en") -> str:
    """
    Generates TTS MP3 audio for given text and language (en / hi).
    """
    if not TRY_GTTS or not text:
        return ""

    gtts_lang = LANG_MAP.get(lang, "en")
    text_hash = str(abs(hash(text + gtts_lang)))
    filename = f"tts_{gtts_lang}_{text_hash}.mp3"
    filepath = os.path.join(CACHE_DIR, filename)

    if os.path.exists(filepath):
        return f"/static/tts_cache/{filename}"

    try:
        tts = gTTS(text=text, lang=gtts_lang, slow=False)
        tts.save(filepath)
        return f"/static/tts_cache/{filename}"
    except Exception as e:
        print(f"[TTS Error] Could not generate audio: {e}")
        return ""
