# main.py
import os
import sys
import subprocess
import logging
from pathlib import Path

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

def run_tests():
    """Запускает тесты проекта."""
    logger.info("🧪 Запуск тестов...")
    try:
        # Запуск test_all.py как подпроцесса для изоляции
        result = subprocess.run(
            [sys.executable, "test_all.py"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        logger.info("✅ Тесты пройдены успешно!")
        print(result.stdout) # Выводим лог тестов для информации
        return True
    except subprocess.CalledProcessError as e:
        logger.error("❌ Тесты провалены!")
        print(e.output) # Выводим лог ошибок тестов
        return False
    except FileNotFoundError:
        logger.error("❌ Файл test_all.py не найден!")
        return False

def build_exe():
    """Запускает сборку EXE."""
    logger.info("🔨 Запуск сборки EXE...")
    try:
        # Запуск build_exe.py как подпроцесса
        result = subprocess.run(
            [sys.executable, "build_exe.py"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        logger.info("✅ Сборка EXE завершена успешно!")
        print(result.stdout) # Выводим лог сборки для информации
        return True
    except subprocess.CalledProcessError as e:
        logger.error("❌ Ошибка при сборке EXE!")
        print(e.output) # Выводим лог ошибок сборки
        return False
    except FileNotFoundError:
        logger.error("❌ Файл build_exe.py не найден!")
        return False

def build_apk():
    """Запускает сборку APK."""
    logger.info("🤖 Запуск сборки APK...")
    try:
        # Запуск build_apk.py как подпроцесса
        result = subprocess.run(
            [sys.executable, "build_apk.py"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        logger.info("✅ Сборка APK завершена успешно!")
        print(result.stdout) # Выводим лог сборки для информации
        return True
    except subprocess.CalledProcessError as e:
        logger.error("❌ Ошибка при сборке APK!")
        print(e.output) # Выводим лог ошибок сборки
        return False
    except FileNotFoundError:
        logger.error("❌ Файл build_apk.py не найден!")
        return False

def main():
    """Главная функция централизованного запуска."""
    logger.info("🚀 Централизованный запуск проекта LV-REX")

    # 1. Запуск тестов
    if not run_tests():
        logger.error("💥 Завершение из-за проваленных тестов.")
        sys.exit(1)

    # 2. Сборка EXE
    logger.info("="*50)
    if build_exe():
        logger.info("🎉 EXE успешно собран! Можно начинать тестировать.")
        exe_path = Path("dist") / "LV-REX.exe"
        if exe_path.exists():
             logger.info(f"📁 EXE находится по пути: {exe_path.resolve()}")
    else:
        logger.error("💥 Сборка EXE завершилась с ошибкой.")
        # Можно решить, продолжать ли сборку APK в случае ошибки EXE
        # sys.exit(1) # Раскомментируй, если нужно остановиться

    # 3. Сборка APK
    logger.info("="*50)
    logger.info("⏳ Переход к сборке APK (может занять длительное время)...")
    if build_apk():
        logger.info("🎉 APK успешно собран!")
        # Путь к APK может зависеть от настроек buildozer.spec, обычно в bin/
        apk_files = list(Path("bin").glob("*.apk"))
        if apk_files:
            logger.info(f"📁 APK находится по пути: {apk_files[0].resolve()}")
        else:
            logger.warning("📁 Файл APK не найден в папке bin/. Проверьте настройки buildozer.")
    else:
        logger.error("💥 Сборка APK завершилась с ошибкой.")

    logger.info("🏁 Централизованный запуск завершен.")

if __name__ == "__main__":
    main()
