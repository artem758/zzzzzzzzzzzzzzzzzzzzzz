# screens/analytics.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AnalyticsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'analytics'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Аналитика", font_size=24))
        layout.add_widget(Label(text="Данные по использованию (заглушка)", size_hint_y=None, height=40))

        btn = Button(text="Назад", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)

        self.add_widget(layout)