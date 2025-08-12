# core/associative_memory.py
import json
import os
from collections import defaultdict
from difflib import SequenceMatcher

class AssociativeMemory:
    def __init__(self, file_path="memory/associations.json"):
        self.file_path = file_path
        self.associations = defaultdict(lambda: defaultdict(float))  # {input: {output: weight}}
        self.load()

    def learn(self, input_text: str, output_text: str, feedback=1.0):
        """Учит ассоциацию: input → output"""
        similarity = SequenceMatcher(None, input_text, output_text).ratio()
        weight = feedback * (1 + similarity)  # Чем больше схожесть — тем сильнее связь
        self.associations[input_text][output_text] += weight
        self.save()

    def recall(self, input_text: str, top_k=3):
        """Вспоминает похожие ситуации"""
        results = []
        for stored_input, outputs in self.associations.items():
            similarity = SequenceMatcher(None, input_text, stored_input).ratio()
            if similarity > 0.3:  # Порог схожести
                for output, weight in outputs.items():
                    results.append((output, weight * similarity))
        results.sort(key=lambda x: x[1], reverse=True)
        return [text for text, _ in results[:top_k]]

    def save(self):
        """Сохраняет память в JSON"""
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump({k: dict(v) for k, v in self.associations.items()}, f, ensure_ascii=False, indent=2)

    def load(self):
        """Загружает память из JSON"""
        if os.path.exists(self.file_path):
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                for k, v in data.items():
                    self.associations[k] = defaultdict(float, v)