
import os
import tempfile

from persian_speech_runtime import PiperSpeechEngine
import threading
import time


_engine = None
_engine_lock = threading.Lock()
_synthesis_lock = threading.Lock()


def get_tts_engine():
    global _engine

    if _engine is None:
        with _engine_lock:
            if _engine is None:
                print("[TTS] Loading Persian Piper model...")
                start = time.perf_counter()

                _engine = PiperSpeechEngine()

                elapsed = time.perf_counter() - start
                print(f"[TTS] Model loaded in {elapsed:.2f} seconds")

    return _engine


def generate_speech(text):
    """
    تبدیل متن فارسی به فایل WAV با استفاده از مدل بارگذاری‌شده در حافظه
    """

    temp_file = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )

    output_path = temp_file.name
    temp_file.close()

    try:
        engine = get_tts_engine()

        start = time.perf_counter()

        with _synthesis_lock:
            engine.save(text, output_path)

        elapsed = time.perf_counter() - start
        print(f"[TTS] Speech generated in {elapsed:.2f} seconds")

        with open(output_path, "rb") as audio_file:
            audio_data = audio_file.read()

        return audio_data

    finally:
        if os.path.exists(output_path):
            os.remove(output_path)