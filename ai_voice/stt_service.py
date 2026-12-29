
import os
import tempfile
import time
from faster_whisper import WhisperModel


_model = WhisperModel("small", device="cpu", compute_type="int8")


def get_model():
    global _model

    if _model is None:
        _model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    return _model


def transcribe_audio(audio_data, extension=".wav"):
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp_file:
            temp_file.write(audio_data)
            temp_path = temp_file.name

        model = get_model()
        start_time = time.perf_counter()
        segments, info = model.transcribe(
            temp_path,
            language="fa",
            beam_size=3,
            vad_filter=False,
            condition_on_previous_text=False,
            temperature=0
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()
        print(
    f"[STT] Transcription completed in "
    f"{time.perf_counter() - start_time:.2f} seconds"
)
        return {
            "success": True,
            "text": text,
            "language": info.language
        }

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
