# build_apk.py
import subprocess
import sys
import os
import logging
from pathlib import Path

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)


def build_apk():
    """Сборка APK с помощью Buildozer."""
    logger.info("🔨 Начинаем сборку APK...")

    # Проверяем, что мы в правильной директории (где buildozer.spec)
    spec_file = "buildozer.spec"
    if not os.path.exists(spec_file):
        logger.error(f"❌ Файл {spec_file} не найден в текущей директории ({os.getcwd()})!")
        logger.info("   Убедитесь, что вы запускаете этот скрипт из корня проекта.")
        return False
    else:
        logger.info(f"✅ Файл спецификации найден: {os.path.abspath(spec_file)}")

    # Формируем команду для Buildozer
    cmd = ["buildozer", "android", "debug"]  # или "android release"

    logger.info("🚀 Запускаем Buildozer...")
    logger.info(f"   Команда: {' '.join(cmd)}")
    logger.info(f"   Рабочая директория: {os.getcwd()}")

    # Проверим, доступен ли buildozer в PATH
    try:
        buildozer_check = subprocess.run(
            ["buildozer", "--version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        if buildozer_check.returncode == 0:
            logger.info(
                f"✅ Buildozer найден. Версия: {buildozer_check.stdout.strip().splitlines()[0] if buildozer_check.stdout else 'Неизвестна'}")
        else:
            logger.warning(f"⚠️ Buildozer вернул код {buildozer_check.returncode} при проверке версии.")
            logger.debug(f"   STDOUT version check: {buildozer_check.stdout}")
            logger.debug(f"   STDERR version check: {buildozer_check.stderr}")
    except FileNotFoundError:
        logger.error("❌ Buildozer не найден в системе (PATH).")
        logger.info("   Установите его командой: pip install buildozer")
        logger.info("   Или убедитесь, что путь к нему добавлен в переменную окружения PATH.")
        return False
    except Exception as e:
        logger.error(f"⚠️ Ошибка при проверке версии Buildozer: {e}")

    try:
        # Запускаем Buildozer
        logger.info("⏳ Выполняем команду Buildozer... (может занять несколько минут)")
        result = subprocess.run(
            cmd,
            # check=True, # Убираем check=True, чтобы вручную обработать вывод
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        logger.info(f"🏁 Процесс Buildozer завершён. Код возврата: {result.returncode}")

        if result.stdout:
            logger.info("📄 STDOUT от Buildozer:")
            # Выводим построчно для лучшей читаемости
            for line in result.stdout.splitlines():
                logger.info(f"   {line}")
        else:
            logger.info("📄 STDOUT от Buildozer: (пусто)")

        if result.stderr:
            logger.info("📄 STDERR от Buildozer:")
            for line in result.stderr.splitlines():
                logger.error(f"   {line}")
        else:
            logger.info("📄 STDERR от Buildozer: (пусто)")

        if result.returncode == 0:
            logger.info("✅ APK собран успешно (по коду возврата)!")

            # Проверяем, появился ли APK
            apk_dir = Path("bin")
            if apk_dir.exists():
                apk_files = list(apk_dir.glob("*.apk"))
                if apk_files:
                    logger.info(f"📁 APK найден: {apk_files[0].resolve()}")
                    return True
                else:
                    logger.warning("📁 Папка bin существует, но APK файлы не найдены.")
                    return True  # Считаем успехом, так как команда завершилась без ошибок
            else:
                logger.warning("📁 Папка bin не найдена. Проверьте настройки buildozer.")
                return True  # Считаем успехом, так как команда завершилась без ошибок

        else:
            logger.error("❌ Ошибка сборки APK! Buildozer завершился с ненулевым кодом.")
            # logger.error(f"Команда: {' '.join(e.cmd)}")
            # logger.error(f"Код ошибки: {e.returncode}")
            # logger.error("STDOUT:")
            # logger.error(e.stdout)
            # logger.error("STDERR:")
            # logger.error(e.stderr) # <-- Вот это важно!
            return False

    except Exception as e:
        logger.error(f"❌ Критическая ошибка при запуске Buildozer: {e}")
        return False


def main():
    """Главная функция скрипта сборки APK."""
    logger.info("🚀 Запуск билдера APK...")
    success = build_apk()
    if success:
        logger.info("🎉 Сборка APK завершена!")
    else:
        logger.error("💥 Сборка APK завершилась с ошибками!")
        sys.exit(1)  # Выход с кодом ошибки


if __name__ == "__main__":
    main()