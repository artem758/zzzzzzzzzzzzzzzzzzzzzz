import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

logger = logging.getLogger(__name__)


class MemoryManager:
    def __init__(self):
        self.history_file = Path("user_data.json")
        self.max_history = 10
        self.subscription_duration = timedelta(days=30)
        logger.info("Инициализация менеджера памяти")

    def load_history(self):
        try:
            if self.history_file.exists():
                with open(self.history_file, "r") as f:
                    data = json.load(f)
                    # Проверка актуальности подписки
                    if data.get("subscription_end"):
                        end_date = datetime.fromisoformat(data["subscription_end"])
                        if end_date < datetime.now():
                            data["subscription_end"] = None
                    return data
            return {"history": [], "subscription_end": None}
        except Exception as e:
            logger.error(f"Ошибка загрузки истории: {str(e)}")
            return {}

    def save_history(self, data):
        try:
            with open(self.history_file, "w") as f:
                json.dump(data, f, indent=2)
            logger.info("История сохранена")
        except Exception as e:
            logger.error(f"Ошибка сохранения истории: {str(e)}")