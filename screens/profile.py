from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

class ProfileScreen(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("👤 Профиль пользователя"))

        self.name = QLineEdit()
        self.name.setPlaceholderText("Имя")
        layout.addWidget(self.name)

        self.bg = QLineEdit()
        self.bg.setPlaceholderText("Фон (цвет или путь к изображению)")
        layout.addWidget(self.bg)

        self.font = QLineEdit()
        self.font.setPlaceholderText("Шрифт")
        layout.addWidget(self.font)

        save_btn = QPushButton("Сохранить")
        layout.addWidget(save_btn)

        self.setLayout(layout)
