# core/tts.py
import logging
import pyttsx3

logger = logging.getLogger(__name__)


class TTS:
    """Текстовый синтезатор для голосовых ответов"""

    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            self.set_voice("ru")  # Устанавливаем русский голос
            logger.info("🗣️ TTS: Инициализирован")
        except Exception as e:
            logger.error(f"❌ TTS: Ошибка инициализации: {e}")
            self.engine = None

    def set_voice(self, lang="ru"):
        """Устанавливает голос в зависимости от языка"""
        if not self.engine:
            return
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if lang.lower() in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break

    def speak(self, text):
        """Произносит текст вслух"""
        if not self.engine:
            logger.error("❌ TTS: Невозможно произнести текст (модуль не доступен)")
            return
        try:
            logger.info(f"🗣️ TTS: Произношу: {text[:50]}...")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"❌ TTS: Ошибка при произношении: {e}")