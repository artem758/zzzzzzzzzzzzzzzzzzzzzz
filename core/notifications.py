# core/notifications.py
from kivy.uix.modalview import ModalView
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
import qrcode
from io import BytesIO
from PIL import Image as PILImage


class PaymentBlocker:
    def __init__(self):
        self.link = "https://b2b.cbrpay.ru/AS1B006I07V0MFDC9QK9FCQKK9KQPO75"
        self.popup = None

    def show_qr_popup(self):
        qr = qrcode.make(self.link)
        buf = BytesIO()
        qr.save(buf, format="PNG")
        buf.seek(0)

        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        title = Label(text="ДОСТУП ЗАПРЕЩЕН", font_size=24, size_hint_y=None, height=50)
        layout.add_widget(title)

        qr_img = Image(texture=self._load_texture(buf), size_hint_y=None, height=200)
        layout.add_widget(qr_img)

        link_label = Label(text=f"Оплатите подписку:\n{self.link}", halign='center')
        layout.add_widget(link_label)

        # Поле ввода секретного кода
        code_label = Label(text="Или введите секретный код:", size_hint_y=None, height=30)
        layout.add_widget(code_label)
        self.code_input = TextInput(hint_text="Секретный код", multiline=False, size_hint_y=None, height=40)
        layout.add_widget(self.code_input)

        # Кнопка проверки оплаты/кода
        check_btn = Button(text="Проверить оплату/код", size_hint_y=None, height=50)
        check_btn.bind(on_press=self._check_payment_or_code)
        layout.add_widget(check_btn)

        self.popup = ModalView(auto_dismiss=False, size_hint=(0.9, 0.9))
        self.popup.add_widget(layout)
        self.popup.open()

    def _load_texture(self, buf):
        from kivy.core.image import Image as CoreImage
        return CoreImage(BytesIO(buf.getvalue()), ext="png").texture

    def _check_payment_or_code(self, *args):
        from core.payment import PaymentSystem
        ps = PaymentSystem()
        entered_code = self.code_input.text.strip()
        if ps.activate(entered_code):
            print("✅ Доступ разблокирован через код")
            self.popup.dismiss()
        else:
            # Здесь можно добавить проверку реальной оплаты через API
            # Пока просто показываем сообщение
            self.code_input.text = ""  # Очищаем поле
            self.code_input.hint_text = "Неверный код. Попробуйте снова."

    def get_blocking_widget(self):
        # Возвращаем виджет, который блокирует весь UI
        # Можно вернуть пустой BoxLayout или сам popup.content
        from kivy.uix.boxlayout import BoxLayout
        return BoxLayout()  # Пока пустой, можно улучшить