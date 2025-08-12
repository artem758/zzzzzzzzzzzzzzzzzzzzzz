# screens/video_assist.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class VideoAssistScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'video_assist'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Видеопомощник", font_size=24))
        layout.add_widget(Label(text="Анализ видео в реальном времени (заглушка)", size_hint_y=None, height=40))

        self.analyze_btn = Button(text="▶ Начать анализ", size_hint_y=None, height=60)
        self.analyze_btn.bind(on_press=self.toggle_analysis)
        layout.add_widget(self.analyze_btn)

        btn = Button(text="Назад", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)

        self.add_widget(layout)

    def toggle_analysis(self, *args):
        if self.analyze_btn.text == "▶ Начать анализ":
            self.analyze_btn.text = "⏹ Остановить анализ"
        else:
            self.analyze_btn.text = "▶ Начать анализ"