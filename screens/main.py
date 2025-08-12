from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.properties import ObjectProperty
import logging

logger = logging.getLogger(__name__)


class ChatBubble(BoxLayout):
    """Вспомогательный класс для отображения сообщений в чате"""
    text = ObjectProperty("")
    is_user = ObjectProperty(True)


class MainScreen(Screen):
    """Главный экран приложения с чат-интерфейсом"""

    chat_container = ObjectProperty(None)
    input_field = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = "main"
        logger.info("Инициализация MainScreen")
        self.setup_ui()

    def setup_ui(self):
        """Настройка пользовательского интерфейса"""
        logger.info("Настройка UI для MainScreen")
        # Основной макет
        main_layout = BoxLayout(orientation='vertical')

        # Область чата (с прокруткой)
        scroll_view = ScrollView()
        self.chat_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=10,
            padding=10
        )
        self.chat_container.bind(minimum_height=self.chat_container.setter('height'))
        scroll_view.add_widget(self.chat_container)

        # Поле ввода и кнопка отправки
        input_layout = BoxLayout(size_hint_y=0.15)
        self.input_field = TextInput(
            multiline=True,
            hint_text="Введите сообщение...",
            size_hint_x=0.85
        )
        send_button = Button(
            text="Отправить",
            size_hint_x=0.15,
            on_press=self.send_message
        )
        input_layout.add_widget(self.input_field)
        input_layout.add_widget(send_button)

        # Добавляем все элементы в основной макет
        main_layout.add_widget(scroll_view)
        main_layout.add_widget(input_layout)

        # Добавляем приветственное сообщение
        self.add_message("Бот", "Привет! Я ваш голосовой ассистент. Как я могу вам помочь?", is_user=False)

        self.add_widget(main_layout)
        logger.info("UI MainScreen настроен")

    def add_message(self, sender, text, is_user=False):
        """Добавляет сообщение в чат"""
        logger.debug(f"Добавление сообщения от {sender}: {text[:50]}...")
        bubble = ChatBubble(
            text=text,
            is_user=is_user,
            size_hint_y=None,
            height=Window.height * 0.1 if len(text) > 50 else Window.height * 0.05
        )
        self.chat_container.add_widget(bubble)
        self.chat_container.height += bubble.height

        # Прокручиваем вниз к последнему сообщению
        self.chat_container.parent.scroll_y = 0

    def send_message(self, instance):
        """Обрабатывает отправку сообщения"""
        message = self.input_field.text.strip()
        if message:
            # Отображаем сообщение пользователя
            self.add_message("Вы", message, is_user=True)

            # Очищаем поле ввода
            self.input_field.text = ""

            # Проверяем Family Pass
            if message == "Антильский клинок":
                self.add_message("Бот", "Код активирован. Доступ предоставлен для всей семьи.", is_user=False)
            else:
                self.add_message("Бот", "Спасибо за сообщение! Я пока что в разработке.", is_user=False)