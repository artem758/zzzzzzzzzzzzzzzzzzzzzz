# screens/about.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AboutScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'about'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="О программе LV-REX", font_size=24))
        layout.add_widget(Label(text="Версия: 1.0.0", size_hint_y=None, height=40))
        layout.add_widget(Label(
            text="Многофункциональный ИИ-ассистент с поддержкой текста, голоса и анализа изображений.",
            halign='left',
            text_size=(400, None)
        ))

        btn = Button(text="Назад", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)

        self.add_widget(layout)