# core/ai.py
import logging
from ollama import Client

logger = logging.getLogger(__name__)


class AISystem:
    def __init__(self):
        self.client = Client()
        self.model = "deepseek-r1"
        logger.info("Инициализирован AI модуль")

    def ask_text(self, prompt: str) -> str:
        try:
            response = self.client.chat(model=self.model, messages=[
                {"role": "user", "content": prompt}
            ])
            return response['message']['content']
        except Exception as e:
            logger.error(f"Ошибка при запросе к ИИ: {e}")
            return "Произошла ошибка при обработке запроса."

    def process_image(self, image_path: str) -> str:
        # Здесь можно добавить логику анализа изображений
        return "Описание изображения пока недоступно."