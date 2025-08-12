from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton

class VisionInputScreen(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("🖼️ Обработка изображения"))

        upload_btn = QPushButton("Загрузить изображение")
        layout.addWidget(upload_btn)

        analyze_btn = QPushButton("Анализировать")
        layout.addWidget(analyze_btn)

        self.setLayout(layout)
