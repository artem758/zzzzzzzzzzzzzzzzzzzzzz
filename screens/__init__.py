# Импорт всех экранов для удобного использования в проекте
from .main import MainScreen
from .login import LoginScreen
from .register import RegisterScreen
from .settings import SettingsScreen
from .about import AboutScreen

# Экспорт всех классов экранов
__all__ = [
    'MainScreen',
    'LoginScreen',
    'RegisterScreen',
    'SettingsScreen',
    'AboutScreen'
]