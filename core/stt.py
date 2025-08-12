# core/stt.py
import logging
import speech_recognition as sr
import threading

logger = logging.getLogger(__name__)

# Проверяем доступность модуля SpeechRecognition
try:
    import speech_recognition

    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False
    logger.warning("🔇 STT: Модуль SpeechRecognition недоступен")


class STT:
    """Система распознавания речи"""

    def __init__(self):
        if not SR_AVAILABLE:
            logger.error("❌ STT: Невозможно инициализировать (SpeechRecognition не установлен)")
            return
        try:
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            logger.info("🎙️ STT: Микрофон инициализирован")
        except Exception as e:
            logger.error(f"❌ STT: Ошибка инициализации микрофона: {e}")
            self.recognizer = None
            self.microphone = None

    def listen_in_background(self, callback):
        """Запускает прослушивание в фоновом потоке"""
        if not self.recognizer or not self.microphone:
            logger.error("🎙️ STT: Невозможно начать прослушивание (модуль не доступен)")
            return

        def listen_loop():
            logger.info("🎙️ STT: Начало прослушивания...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)
                while True:
                    try:
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                        text = self.recognizer.recognize_google(audio, language="ru-RU")
                        logger.info(f"🎙️ STT: Распознан текст: {text}")
                        callback(text)
                    except sr.WaitTimeoutError:
                        logger.debug("🎙️ STT: Таймаут прослушивания")
                    except sr.UnknownValueError:
                        logger.debug("🎙️ STT: Не удалось распознать речь")
                    except Exception as e:
                        logger.error(f"❌ STT: Ошибка распознавания: {e}")

        threading.Thread(target=listen_loop, daemon=True).start()

    def stop(self):
        """Останавливает прослушивание"""
        logger.info("🎙️ STT: Прослушивание остановлено")
        # Завершаем фоновый поток