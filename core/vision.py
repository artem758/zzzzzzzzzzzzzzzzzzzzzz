# core/vision.py
from kivy.utils import platform

class VisionSystem:
    def capture_and_analyze(self):
        if platform == 'android':
            return self._capture_camera()
        else:
            return self._capture_screen()

    def _capture_camera(self):
        # Логика камеры для Android
        print("📷 Захват изображения с камеры (Android)")
        # Здесь будет код для работы с камерой через jnius
        # Например: сохранение в temp_image.jpg
        return "temp_image.jpg"

    def _capture_screen(self):
        # Логика скриншота для ПК
        print("🖥 Захват скриншота экрана (ПК)")
        try:
            import mss
            with mss.mss() as sct:
                sct.shot(output="screenshot.png")
            return "screenshot.png"
        except ImportError:
            print("❌ mss не установлен")
            return None