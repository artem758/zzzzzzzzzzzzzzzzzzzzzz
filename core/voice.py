# core/voice.py
from faster_whisper import WhisperModel
import pyttsx3
import tempfile
import soundfile as sf
import numpy as np

class STT:
    def __init__(self, model_size="small"):
        self.model = WhisperModel(model_size, device="cpu", compute_type="int8")

    def transcribe_bytes(self, audio_bytes: bytes) -> str:
        # Сохраняем байты во временный WAV файл
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
            tmp_file.write(audio_bytes)
            tmp_path = tmp_file.name

        # Распознаём речь
        segments, _ = self.model.transcribe(tmp_path, language="ru")
        text = " ".join([segment.text for segment in segments])
        return text

class TTS:
    def __init__(self):
        self.engine = pyttsx3.init()
        # Настройка голоса (по желанию)
        # voices = self.engine.getProperty('voices')
        # self.engine.setProperty('voice', voices[0].id) # Выбрать голос

    def speak(self, text: str):
        self.engine.say(text)
        self.engine.runAndWait()