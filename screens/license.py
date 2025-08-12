# screens/license.py
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class LicenseScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'license'

        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text="Лицензия", font_size=24))

        license_text = """
MIT License

Copyright (c) 2025 LV-REX

Данное программное обеспечение предоставляется «как есть», без каких-либо гарантий.
"""
        layout.add_widget(Label(
            text=license_text,
            text_size=(400, None),
            halign='left'
        ))

        back_btn = Button(text="Назад", size_hint_y=None, height=50)
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'main'))
        layout.add_widget(back_btn)

        self.add_widget(layout)