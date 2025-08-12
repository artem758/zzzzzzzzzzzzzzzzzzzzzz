import hashlib
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class RegistrationManager:
    def __init__(self):
        self.users_file = Path("users.json")
        logger.info("Инициализация менеджера регистрации")

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username, password):
        try:
            if self.users_file.exists():
                with open(self.users_file, "r") as f:
                    users = json.load(f)
            else:
                users = {}

            if username in users:
                logger.warning("Пользователь уже существует")
                return False

            users[username] = self.hash_password(password)
            with open(self.users_file, "w") as f:
                json.dump(users, f)
            logger.info(f"Регистрация пользователя {username}")
            return True
        except Exception as e:
            logger.error(f"Ошибка регистрации: {str(e)}")
            return False