from dataclasses import dataclass, field
from typing import Optional
from PyQt6.QtWidgets import QApplication

from .settings import AppSettings
from .translator import Translator
from .icon_manager import IconManager
from ..widgets.theme_manager import ThemeManager


@dataclass
class ApplicationContext:
    settings: AppSettings
    translator: Translator
    theme_manager: ThemeManager
    icon_manager: IconManager
    app: Optional[QApplication] = field(default=None)

    def __post_init__(self):
        self.theme_manager.set_settings(self.settings)

    def get_theme_icon(self):
        is_dark = self.theme_manager.should_use_dark()
        return self.icon_manager.create_theme_icon(
            self.theme_manager.get_current_theme(),
            is_dark
        )
