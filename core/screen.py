import platform
import numpy as np

class ScreenCapturer:
    def __init__(self):
        self.platform = platform.system()

    def capture(self) -> np.ndarray:
        if self.platform == "Windows":
            return self._capture_windows()
        elif self.platform == "Linux":
            return self._capture_linux()
        else:
            raise NotImplementedError(f"Platform {self.platform} not supported")

    def _capture_windows(self) -> np.ndarray:
        from mss import mss
        with mss() as sct:
            monitor = sct.monitors[1]
            return np.array(sct.grab(monitor))

    def _capture_linux(self) -> np.ndarray:
        import pyautogui
        return np.array(pyautogui.screenshot())