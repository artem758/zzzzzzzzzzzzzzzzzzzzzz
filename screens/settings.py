# screens/settings.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox

class SettingsScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'settings'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Настройки", font_size=24))

        # Тема
        theme_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        theme_layout.add_widget(Label(text="Тёмная тема:"))
        self.theme_checkbox = CheckBox()
        theme_layout.add_widget(self.theme_checkbox)
        layout.add_widget(theme_layout)

        # Уведомления
        notify_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=40)
        notify_layout.add_widget(Label(text="Уведомления:"))
        self.notify_checkbox = CheckBox(active=True)
        notify_layout.add_widget(self.notify_checkbox)
        layout.add_widget(notify_layout)

        # Кнопка сохранения
        save_btn = Button(text="Сохранить", size_hint_y=None, height=50)
        save_btn.bind(on_press=self.save_settings)
        layout.add_widget(save_btn)

        # Назад
        back_btn = Button(text="Назад", size_hint_y=None, height=50)
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)

        self.add_widget(layout)

    def save_settings(self, *args):
        # Здесь будет логика сохранения
        print("Настройки сохранены")
        pass