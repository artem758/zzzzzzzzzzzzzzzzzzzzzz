# test_model.py
from faster_whisper import WhisperModel
import os

model_path = "models/faster-whisper-small"

print(f"[🔍] Проверка пути: {os.path.abspath(model_path)}")

# Проверка: существует ли путь?
if not os.path.exists(model_path):
    print(f"[❌] Путь не существует: {model_path}")
    print("[💡] Проверь, что папка 'models/faster-whisper-small' существует и распакована.")
    input("Нажмите Enter для выхода...")
    exit()

# Проверка: это папка?
if not os.path.isdir(model_path):
    print(f"[❌] Это не папка! {model_path}")
    print(f"[📁] Тип: {os.path.isfile(model_path) and 'Файл' or 'Неизвестно'}")
    print("[💡] Убедись, что ты распаковал архив в папку, а не оставил .zip.")
    input("Нажмите Enter для выхода...")
    exit()

# Проверка: есть ли нужные файлы?
required_files = ["config.json", "model.bin", "tokenizer.json"]
missing = [f for f in required_files if not os.path.exists(os.path.join(model_path, f))]

if missing:
    print(f"[❌] Не хватает файлов: {missing}")
    print("[💡] Модель неполная. Скачай заново и распакуй правильно.")
    input("Нажмите Enter для выхода...")
    exit()

# Если всё ок — загружаем модель
try:
    print(f"[✅] Папка найдена: {len(os.listdir(model_path))} файлов. Загружаю модель...")
    model = WhisperModel(model_path, device="cpu", compute_type="int8")
    print("[🎉] Модель faster-whisper успешно загружена!")
except Exception as e:
    print(f"[💥] Ошибка при загрузке модели: {e}")
    input("Нажмите Enter для выхода...")
