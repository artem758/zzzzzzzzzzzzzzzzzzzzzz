# screens/login.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'

        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        layout.add_widget(Label(text="Вход", font_size=32, size_hint_y=None, height=50))

        # Логин
        layout.add_widget(Label(text="Логин (Email):", halign='left'))
        self.login_input = TextInput(hint_text="Введите email", multiline=False)
        layout.add_widget(self.login_input)

        # Пароль
        layout.add_widget(Label(text="Пароль:", halign='left'))
        self.password_input = TextInput(hint_text="Введите пароль", password=True, multiline=False)
        layout.add_widget(self.password_input)

        # Показать пароль
        show_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        self.show_pass = CheckBox()
        self.show_pass.bind(active=self.toggle_password)
        show_layout.add_widget(self.show_pass)
        show_layout.add_widget(Label(text="Показать пароль"))
        layout.add_widget(show_layout)

        # Кнопка входа
        login_btn = Button(text="Войти", size_hint_y=None, height=50)
        login_btn.bind(on_press=self.do_login)
        layout.add_widget(login_btn)

        # Регистрация
        reg_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        reg_layout.add_widget(Label(text="Нет аккаунта?"))
        reg_btn = Button(text="Зарегистрироваться", size_hint_x=None, width=200)
        reg_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'register'))
        reg_layout.add_widget(reg_btn)
        layout.add_widget(reg_layout)

        self.add_widget(layout)

    def toggle_password(self, instance, value):
        self.password_input.password = not value

    def do_login(self, *args):
        # Здесь будет логика входа
        self.manager.current = 'main'