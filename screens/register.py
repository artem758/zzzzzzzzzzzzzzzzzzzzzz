# screens/register.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'register'

        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        layout.add_widget(Label(text="Регистрация", font_size=32, size_hint_y=None, height=50))

        # Поля
        layout.add_widget(Label(text="Имя:"))
        self.first_name = TextInput(hint_text="Введите имя", multiline=False)
        layout.add_widget(self.first_name)

        layout.add_widget(Label(text="Email:"))
        self.email = TextInput(hint_text="Введите email", multiline=False)
        layout.add_widget(self.email)

        layout.add_widget(Label(text="Пароль:"))
        self.password = TextInput(hint_text="Введите пароль", password=True, multiline=False)
        layout.add_widget(self.password)

        layout.add_widget(Label(text="Подтвердите пароль:"))
        self.confirm = TextInput(hint_text="Повторите пароль", password=True, multiline=False)
        layout.add_widget(self.confirm)

        # Кнопка
        reg_btn = Button(text="Зарегистрироваться", size_hint_y=None, height=50)
        reg_btn.bind(on_press=self.do_register)
        layout.add_widget(reg_btn)

        # Вход
        login_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        login_layout.add_widget(Label(text="Уже есть аккаунт?"))
        login_btn = Button(text="Войти", size_hint_x=None, width=100)
        login_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        login_layout.add_widget(login_btn)
        layout.add_widget(login_layout)

        self.add_widget(layout)

    def do_register(self, *args):
        # Здесь будет логика регистрации
        self.manager.current = 'login'