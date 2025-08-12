from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTextEdit

class NotificationsScreen(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        layout.addWidget(QLabel("🔔 Уведомления"))

        self.notes = QTextEdit()
        self.notes.setReadOnly(True)
        self.notes.setText("Обновления, ошибки, лицензии...")
        layout.addWidget(self.notes)

        self.setLayout(layout)
