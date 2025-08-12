# builder.py
import subprocess
import sys
import os
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

def build_exe():
    """Сборка EXE с помощью PyInstaller."""
    logger.info("🔨 Начинаем сборку EXE...")

    # Определяем путь к основному скрипту и директориям
    main_script = "main.py"
    dist_dir = "dist"
    work_dir = "build" # Временная директория для PyInstaller
    spec_dir = "."     # Где будет .spec файл

    # Проверяем, существует ли main.py
    if not os.path.isfile(main_script):
        logger.error(f"❌ Основной файл {main_script} не найден!")
        return False

    # Создаем директории, если их нет
    os.makedirs(dist_dir, exist_ok=True)
    os.makedirs(work_dir, exist_ok=True)

    # Формируем аргументы для PyInstaller
    # Используем sys.executable, чтобы точно взять питон из текущего venv
    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--noconfirm',       # Не спрашивать подтверждения
        '--onefile',         # Один файл
        '--windowed',        # Без консоли (для GUI приложений)
        f'--distpath={dist_dir}',
        f'--workpath={work_dir}',
        f'--specpath={spec_dir}',
        '--name=LV-REX',     # Имя выходного файла
        # Добавляем данные, если они есть
        # '--add-data=assets;assets', # Раскомментируй, если папка assets существует
        # '--add-data=models;models', # Раскомментируй, если папка models существует
        # '--add-data=payment_data.json;.', # Раскомментируй, если нужен этот файл
        main_script
    ]

    logger.info(f"🚀 Выполняем команду: {' '.join(cmd)}")

    try:
        # Запускаем PyInstaller
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode == 0:
            logger.info("✅ EXE успешно собран!")
            logger.info(result.stdout)
            return True
        else:
            logger.error("❌ Ошибка при сборке EXE:")
            logger.error(result.stderr)
            return False

    except FileNotFoundError:
        logger.error("❌ PyInstaller не найден. Установите его: pip install pyinstaller")
        return False
    except Exception as e:
        logger.error(f"❌ Критическая ошибка при сборке EXE: {e}")
        return False

def main():
    """Главная функция билдера."""
    logger.info("🚀 Запуск централизованного билдера EXE...")
    success = build_exe()
    if success:
        logger.info("🎉 Сборка EXE завершена успешно!")
        exe_path = os.path.join("dist", "LV-REX.exe")
        if os.path.exists(exe_path):
             logger.info(f"📁 EXE находится по пути: {os.path.abspath(exe_path)}")
    else:
        logger.error("💥 Сборка EXE завершилась с ошибками!")
        sys.exit(1) # Выход с кодом ошибки

if __name__ == "__main__":
    main()