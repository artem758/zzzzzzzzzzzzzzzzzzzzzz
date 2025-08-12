# screens/chat.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout


class ChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'chat'

        # Основной layout
        main_layout = BoxLayout(orientation='vertical')

        # История чата
        self.chat_history = GridLayout(cols=1, size_hint_y=None, spacing=10)
        self.chat_history.bind(minimum_height=self.chat_history.setter('height'))

        scroll = ScrollView()
        scroll.add_widget(self.chat_history)
        main_layout.add_widget(scroll)

        # Поле ввода
        input_layout = BoxLayout(size_hint_y=None, height=50)
        self.message_input = TextInput(hint_text="Введите сообщение...")
        self.message_input.bind(on_text_validate=self.send_message)
        send_btn = Button(text="Отправить", size_hint_x=None, width=100)
        send_btn.bind(on_press=self.send_message)
        input_layout.add_widget(self.message_input)
        input_layout.add_widget(send_btn)
        main_layout.add_widget(input_layout)

        # Кнопки
        toolbar = BoxLayout(size_hint_y=None, height=50)
        toolbar.add_widget(Button(text="🎙", on_press=self.start_voice))
        toolbar.add_widget(Button(text="📷", on_press=self.analyze_image))
        toolbar.add_widget(Button(text="⚙", on_press=self.open_settings))
        main_layout.add_widget(toolbar)

        self.add_widget(main_layout)
        self.add_message("Бот", "Привет! Чем могу помочь?", is_user=False)

    def add_message(self, sender, text, is_user=True):
        msg_layout = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            padding=(10, 5)
        )

        label = Label(
            text=f"[b]{sender}:[/b] {text}",
            text_size=(self.width * 0.8, None),
            halign='left' if not is_user else 'right',
            markup=True
        )

        if is_user:
            msg_layout.add_widget(Label(size_hint_x=None, width=20))
            msg_layout.add_widget(label)
        else:
            msg_layout.add_widget(label)
            msg_layout.add_widget(Label(size_hint_x=None, width=20))

        self.chat_history.add_widget(msg_layout)
        self.chat_history.parent.scroll_y = 0

    def send_message(self, *args):
        text = self.message_input.text.strip()
        if text:
            self.add_message("Вы", text, is_user=True)
            self.message_input.text = ''
            # Здесь будет логика ИИ
            self.add_message("Бот", f"Вы сказали: {text}", is_user=False)

    def start_voice(self, *args):
        self.add_message("Система", "🎙 Голосовой ввод", is_user=False)

    def analyze_image(self, *args):
        self.add_message("Система", "📷 Анализ изображения", is_user=False)

    def open_settings(self, *args):
        self.manager.current = 'settings'