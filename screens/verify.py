# screens/verify.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.properties import StringProperty
from core.register import RegisterLogic  # ✅ корректный импорт

class VerifyScreen(Screen):
    email = StringProperty("")
    backend = None  # должен быть установлен извне
    logic = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.layout = BoxLayout(orientation='vertical', padding=40, spacing=20)

        # Заголовок
        self.layout.add_widget(Label(
            text="Verify Email",
            font_size='28sp',
            bold=True,
            color=(0.1, 0.1, 0.1, 1),
            size_hint_y=None,
            height=50
        ))

        # Инструкция
        self.layout.add_widget(Label(
            text="Please enter the verification code sent to your email address.",
            font_size='16sp',
            color=(0.3, 0.3, 0.3, 1),
            halign='center',
            valign='middle'
        ))

        # Поле ввода кода
        self.code_input = TextInput(
            hint_text="Verification Code",
            multiline=False,
            font_size='18sp',
            size_hint_y=None,
            height=50
        )
        self.layout.add_widget(self.code_input)

        # Кнопка подтверждения
        verify_btn = Button(
            text="Verify",
            size_hint_y=None,
            height=50,
            background_color=(0, 0, 0, 1),  # Чёрная кнопка
            color=(1, 1, 1, 1),
            font_size='18sp',
            bold=True
        )
        verify_btn.bind(on_press=lambda _: self.verify_code())  # ✅ убрали instance
        self.layout.add_widget(verify_btn)

        self.add_widget(self.layout)

    def set_email(self, email: str):
        self.email = email
        self.logic = RegisterLogic(self.backend)

    def verify_code(self):
        code = self.code_input.text.strip()
        if not code:
            print("❌ Код не введён")
            return

        if self.logic.verify_code(self.email, code):
            print("✅ Email подтверждён")
            self.manager.current = "main"
        else:
            print("❌ Неверный код")
