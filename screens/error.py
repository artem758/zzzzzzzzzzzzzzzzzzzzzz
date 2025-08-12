# screens/error.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class ErrorScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'error'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Ошибка", font_size=24))
        self.error_label = Label(text="Произошла ошибка", halign='center')
        layout.add_widget(self.error_label)

        btn = Button(text="Назад", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)

        self.add_widget(layout)

    def set_error(self, message: str):
        self.error_label.text = message