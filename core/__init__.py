# Импорт всех основных компонентов ядра
from .ai import AISystem
from .payment import PaymentSystem
from .stt import STT
from .tts import TTS
from .associative_memory import AssociativeMemory

# Экспорт всех классов ядра
__all__ = [
    'AISystem',
    'PaymentSystem',
    'STT',
    'TTS',
    'AssociativeMemory'
]