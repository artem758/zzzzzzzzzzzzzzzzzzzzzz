from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class VoiceInputScreen(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("🎙️ Голосовой ввод"))

        record_btn = QPushButton("Начать запись")
        layout.addWidget(record_btn)

        transcribe_btn = QPushButton("Расшифровать")
        layout.addWidget(transcribe_btn)

        self.setLayout(layout)
