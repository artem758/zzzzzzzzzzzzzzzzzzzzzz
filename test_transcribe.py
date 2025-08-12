import os
import torch
import torchaudio
from transformers import WhisperProcessor, WhisperForConditionalGeneration

# === Возможные пути к модели ===
possible_paths = [
    os.path.abspath("models/whisper-large-v3-russian"),
    os.path.expanduser(r"C:\Users\grand\models\whisper-large-v3-russian")
]

# === Поиск модели ===
MODEL_DIR = None
for path in possible_paths:
    if os.path.isdir(path):
        MODEL_DIR = path
        break

if MODEL_DIR is None:
    print("❌ Модель whisper-large-v3-russian не найдена ни в проекте, ни в глобальной папке.")
    exit(1)

print(f"📦 Модель найдена: {MODEL_DIR}")

# === Загрузка модели и процессора ===
try:
    model = WhisperForConditionalGeneration.from_pretrained(MODEL_DIR, local_files_only=True)
    processor = WhisperProcessor.from_pretrained(MODEL_DIR, local_files_only=True)
except Exception as e:
    print(f"❌ Ошибка загрузки модели: {e}")
    exit(1)

# === Аудиофайл ===
AUDIO_PATH = "input.wav"
if not os.path.isfile(AUDIO_PATH):
    print(f"❌ Аудиофайл не найден: {AUDIO_PATH}")
    exit(1)

print(f"🔊 Загружаем аудио: {AUDIO_PATH}")
waveform, sample_rate = torchaudio.load(AUDIO_PATH)

# === Распознавание ===
print("🧠 Распознаём речь...")
inputs = processor(waveform, sampling_rate=sample_rate, return_tensors="pt")
with torch.no_grad():
    generated_ids = model.generate(inputs["input_features"])
    transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

# === Результат ===
print("\n📝 Результат распознавания:")
print(transcription)
