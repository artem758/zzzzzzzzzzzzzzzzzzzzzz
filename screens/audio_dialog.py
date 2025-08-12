# screens/audio_dialog.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AudioDialogScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'audio_dialog'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Голосовой диалог", font_size=24))
        layout.add_widget(Label(text="Нажмите кнопку для начала записи", size_hint_y=None, height=40))

        self.record_btn = Button(text="🎤 Начать запись", size_hint_y=None, height=60)
        self.record_btn.bind(on_press=self.toggle_recording)
        layout.add_widget(self.record_btn)

        btn = Button(text="Назад", size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(btn)

        self.add_widget(layout)

    def toggle_recording(self, *args):
        if self.record_btn.text == "🎤 Начать запись":
            self.record_btn.text = "⏹ Остановить запись"
        else:
            self.record_btn.text = "🎤 Начать запись"