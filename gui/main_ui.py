# gui/main_ui.py
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

class MainUI(ScreenManager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Window.size = (400, 700)  # Размер окна
        self.add_widget(LoginScreen(name='login'))
        self.add_widget(RegisterScreen(name='register'))
        self.add_widget(MainScreen(name='main'))

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        layout.add_widget(Label(text="Вход", font_size=32))
        btn = Button(text="Войти", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)
        self.add_widget(layout)

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        layout.add_widget(Label(text="Регистрация", font_size=32))
        btn = Button(text="Зарегистрироваться", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'login'))
        layout.add_widget(btn)
        self.add_widget(layout)

class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Главный экран", font_size=24))
        layout.add_widget(Label(text="Добро пожаловать в LV-REX!", halign='center'))
        self.add_widget(layout)