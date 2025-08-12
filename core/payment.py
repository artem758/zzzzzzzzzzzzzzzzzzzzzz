import json
import os
from datetime import datetime, timedelta
import logging

# Настройка логирования
logger = logging.getLogger(__name__)


class PaymentSystem:
    """Система управления оплатой и подписками"""

    FAMILY_PASS_CODE = "Антильский клинок"
    TRIAL_DAYS = 7

    def __init__(self, data_file="payment_data.json"):
        """Инициализация системы оплаты"""
        self.data_file = data_file
        self.data = {
            "trial_start": None,
            "paid": False,
            "family_pass_used": False
        }
        self.load()
        logger.info(f"PaymentSystem инициализирован: {self.data}")

    def load(self):
        """Загружает данные из файла, если он существует"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)

                    # Преобразуем строку даты обратно в datetime объект
                    if data.get("trial_start"):
                        try:
                            data["trial_start"] = datetime.fromisoformat(data["trial_start"])
                        except (TypeError, ValueError):
                            data["trial_start"] = None

                    self.data = data
                logger.debug("Данные оплаты загружены из файла")
            else:
                # Создаем новый файл с начальными значениями
                self._save()
                logger.debug("Создан новый файл данных оплаты")
        except Exception as e:
            logger.error(f"Ошибка загрузки данных оплаты: {str(e)}")
            # В случае ошибки используем начальные значения
            self.data = {
                "trial_start": None,
                "paid": False,
                "family_pass_used": False
            }

    def _save(self):
        """Сохраняет данные в файл"""
        try:
            # Подготовка данных для сохранения (преобразуем datetime в строку)
            save_data = self.data.copy()
            if save_data["trial_start"] and isinstance(save_data["trial_start"], datetime):
                save_data["trial_start"] = save_data["trial_start"].isoformat()

            with open(self.data_file, 'w') as f:
                json.dump(save_data, f, indent=2)
            logger.debug("Данные оплаты сохранены в файл")
        except Exception as e:
            logger.error(f"Ошибка сохранения данных оплаты: {str(e)}")

    def start_trial(self):
        """Начинает пробный период"""
        if not self.data["trial_start"] and not self.data["paid"]:
            self.data["trial_start"] = datetime.now()
            self._save()
            logger.info("Начат пробный период")
            return True
        return False

    def is_trial_active(self):
        """Проверяет, активен ли пробный период"""
        if self.data["trial_start"] and not self.data["paid"]:
            trial_end = self.data["trial_start"] + timedelta(days=self.TRIAL_DAYS)
            return datetime.now() < trial_end
        return False

    def get_trial_status(self):
        """Возвращает статус пробного периода"""
        if self.is_trial_active():
            days_left = (self.data["trial_start"] + timedelta(days=self.TRIAL_DAYS) - datetime.now()).days + 1
            return f"Пробный период: {days_left} дней"
        elif self.data["trial_start"] and not self.data["paid"]:
            return "Пробный период завершен"
        return "Пробный период не начат"

    def is_paid(self):
        """Проверяет, оплачена ли подписка"""
        return self.data["paid"] or self.is_trial_active()

    def try_family_pass(self, message: str) -> bool:
        """
        Пытается активировать Family Pass с помощью секретного кода
        Возвращает True, если код принят и активация прошла успешно
        """
        # Проверяем, что код верный И Family Pass ещё не активирован
        if message.strip() == self.FAMILY_PASS_CODE and not self.data["family_pass_used"]:
            self.data["family_pass_used"] = True
            self.data["paid"] = True
            self._save()
            logger.info("Family Pass успешно активирован")
            return True
        return False

    def get_status(self):
        """Возвращает строку с текущим статусом оплаты"""
        if self.data["paid"]:
            if self.data["family_pass_used"]:
                return "Премиум-доступ активирован (Family Pass)"
            return "Премиум-доступ активирован (оплачено)"
        elif self.is_trial_active():
            days_left = (self.data["trial_start"] + timedelta(days=self.TRIAL_DAYS) - datetime.now()).days + 1
            return f"Пробный период: {days_left} дней"
        elif self.data["trial_start"]:
            return "Пробный период завершен"
        return "Базовый доступ (пробный период не начат)"

    def reset(self):
        """Сбрасывает все данные оплаты (для тестирования)"""
        self.data = {
            "trial_start": None,
            "paid": False,
            "family_pass_used": False
        }
        self._save()
        logger.info("Данные оплаты сброшены")