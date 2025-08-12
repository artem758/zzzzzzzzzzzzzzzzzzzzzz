# test_all.py
import os
import sys
from pathlib import Path
import logging
import traceback

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

# Добавляем корень проекта в путь
project_root = Path(__file__).parent.resolve()
sys.path.insert(0, str(project_root))

# Список для сбора ошибок
errors = []


def log_result(name: str, success: bool, details: str = None):
    """Логирует результат проверки"""
    status = "✅ УСПЕШНО" if success else "❌ ОШИБКА"
    level = logging.INFO if success else logging.ERROR

    logger.log(level, f"[{status}] {name}")
    if details:
        logger.log(level, f"    → {details}")

    if not success:
        errors.append(name)


def test_file_exists(filename: str, relative_path: str = ""):
    """Проверяет существование файла"""
    path = project_root / relative_path / filename
    exists = path.exists()
    log_result(f"Файл {filename}", exists)
    return exists


def test_import(module_name: str, pip_name: str = None):
    """Проверяет импорт модуля"""
    try:
        __import__(module_name)
        log_result(f"Зависимость {pip_name or module_name}", True)
        return True
    except ImportError as e:
        log_result(f"Зависимость {pip_name or module_name}", False, str(e))
        return False


def test_core_modules():
    """Проверяет загрузку и базовую работу всех модулей ядра"""
    modules = [
        ("core.ai", "AISystem"),
        ("core.payment", "PaymentSystem"),
        ("core.stt", "STT"),
        ("core.tts", "TTS"),
        ("core.associative_memory", "AssociativeMemory"),
    ]

    all_passed = True
    for module_path, class_name in modules:
        try:
            module = __import__(module_path, fromlist=[class_name])
            cls = getattr(module, class_name)

            # Пробуем создать экземпляр (если не требует сложных аргументов)
            if class_name in ["STT", "TTS"]:
                instance = cls()
            elif class_name == "PaymentSystem":
                instance = cls("test_payment.json")
            else:
                instance = cls()

            log_result(f"core/{module_path.split('.')[-1]}.py ({class_name})", True)
        except Exception as e:
            tb = traceback.format_exc()
            log_result(f"core/{module_path.split('.')[-1]}.py ({class_name})", False, tb)
            all_passed = False

    return all_passed


def test_screens():
    """Проверяет загрузку экранов"""
    screen_modules = [
        ("screens.login", "LoginScreen"),
        ("screens.register", "RegisterScreen"),
        ("screens.main", "MainScreen"),
        ("screens.settings", "SettingsScreen"),
        ("screens.about", "AboutScreen"),
    ]

    all_passed = True
    for module_path, class_name in screen_modules:
        try:
            module = __import__(module_path, fromlist=[class_name])
            cls = getattr(module, class_name)
            # Не создаем экземпляр, так как это может требовать Kivy окружения
            log_result(f"screens/{module_path.split('.')[-1]}.py ({class_name})", True)
        except Exception as e:
            tb = traceback.format_exc()
            log_result(f"screens/{module_path.split('.')[-1]}.py ({class_name})", False, tb)
            all_passed = False

    return all_passed


def run_test():
    logger.info("🔍 ЗАПУСК ПОЛНОЙ ПРОВЕРКИ ПРОЕКТА")
    logger.info("=" * 60)

    # 1. Проверка файлов
    logger.info("📁 ПРОВЕРКА СУЩЕСТВОВАНИЯ ФАЙЛОВ")
    files_to_check = [
        "main.py",
        ("__init__.py", "core"),
        ("ai.py", "core"),
        ("payment.py", "core"),
        ("stt.py", "core"),
        ("tts.py", "core"),
        ("associative_memory.py", "core"),
        ("__init__.py", "screens"),
        ("main.py", "screens"),
        ("login.py", "screens"),
        ("register.py", "screens"),
        ("settings.py", "screens"),
        ("about.py", "screens"),
        "requirements.txt"
    ]

    for item in files_to_check:
        if isinstance(item, tuple):
            test_file_exists(item[0], item[1])
        else:
            test_file_exists(item)

    # 2. Проверка зависимостей
    logger.info("🧩 ПРОВЕРКА ЗАВИСИМОСТЕЙ")
    deps = [
        ("kivy", "kivy"),
        ("torch", "torch"),
        ("speech_recognition", "SpeechRecognition"),
        ("pyttsx3", "pyttsx3"),
        ("ollama", "ollama"),
        ("numpy", "numpy"),
        ("pyaudio", "PyAudio"),
    ]

    for mod, pip_name in deps:
        test_import(mod, pip_name)

    # 3. Проверка ядра
    logger.info("🧠 ПРОВЕРКА ЯДРА")
    test_core_modules()

    # 4. Проверка экранов
    logger.info("🖥️ ПРОВЕРКА ЭКРАНОВ")
    test_screens()

    # 5. Итог
    logger.info("=" * 60)
    if errors:
        logger.error("❌ НАЙДЕНЫ ОШИБКИ В СЛЕДУЮЩИХ ФАЙЛАХ/МОДУЛЯХ:")
        for error in errors:
            logger.error(f"   • {error}")
        logger.info(f"📊 ВСЕГО ОШИБОК: {len(errors)}")
    else:
        logger.info("✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ УСПЕШНО!")

    logger.info("=" * 60)


if __name__ == "__main__":
    run_test()