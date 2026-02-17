from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QPalette, QColor

import darkdetect


class ThemeManager:
    def __init__(self, settings=None):
        self.settings = settings
        try:
            self.system_is_dark = darkdetect.isDark()
        except:
            self.system_is_dark = False  # Fallback

    def set_settings(self, settings):
        """Устанавливает объект настроек"""
        self.settings = settings

    def get_current_theme(self):
        if not self.settings:
            return "auto"
        return self.settings.get("theme", "auto")

    def should_use_dark(self):
        theme = self.get_current_theme()
        if theme == "auto":
            return self.system_is_dark
        elif theme == "dark":
            return True
        else:
            return False

    def toggle_theme(self):
        if not self.settings:
            return "auto"

        current_theme = self.get_current_theme()

        if current_theme == "auto":
            # Из авто переключаем на противоположную системной
            new_theme = "dark" if not self.system_is_dark else "light"
        elif current_theme == "dark":
            new_theme = "light"
        else:  # light
            new_theme = "dark"

        self.settings.set("theme", new_theme)
        return new_theme

    def get_next_theme(self):
        current_theme = self.get_current_theme()

        if current_theme == "auto":
            return "dark" if not self.system_is_dark else "light"
        elif current_theme == "dark":
            return "light"
        else:  # light
            return "dark"

    def get_theme_name(self, theme_code=None):
        if theme_code is None:
            theme_code = self.get_current_theme()

        theme_names = {
            "auto": "Auto",
            "dark": "Dark",
            "light": "Light"
        }
        return theme_names.get(theme_code, theme_code)

    def apply_theme(self, app: QApplication):
        if self.should_use_dark():
            self._apply_dark_theme(app)
        else:
            self._apply_light_theme(app)

    def _apply_dark_theme(self, app: QApplication):
        palette = QPalette()

        # Базовые цвета для темной темы
        palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.Base, QColor(42, 42, 42))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(66, 66, 66))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
        palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
        app.setPalette(palette)

        # Стили для темной темы
        dark_stylesheet = """
        QMainWindow, QDialog {
            background-color: #353535;
        }
        QGroupBox {
            border: 1px solid #555;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
            color: #ffffff;
            background-color: #2a2a2a;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: #cccccc;
        }
        QPushButton {
            padding: 8px;
            border-radius: 5px;
            border: 1px solid #555;
            background-color: #3a3a3a;
            color: #ffffff;
        }
        QPushButton:hover {
            background-color: #4a4a4a;
            border: 1px solid #666;
        }
        QPushButton:pressed {
            background-color: #2a2a2a;
        }
        QPushButton:disabled {
            background-color: #2a2a2a;
            color: #777;
            border: 1px solid #444;
        }
        QLabel {
            color: #ffffff;
        }
        QProgressBar {
            border: 1px solid #555;
            border-radius: 3px;
            text-align: center;
            color: white;
            background-color: #2a2a2a;
        }
        QProgressBar::chunk {
            background-color: #4CAF50;
            border-radius: 3px;
        }
        QStatusBar {
            background-color: #2a2a2a;
            color: #cccccc;
        }
        QToolButton {
            color: #ffffff;
        }
        """
        app.setStyleSheet(dark_stylesheet)

    def _apply_light_theme(self, app: QApplication):
        palette = QPalette()

        # Базовые цвета для светлой темы
        palette.setColor(QPalette.ColorRole.Window, QColor(240, 240, 240))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(0, 0, 0))
        palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(245, 245, 245))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 220))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(0, 0, 0))
        palette.setColor(QPalette.ColorRole.Text, QColor(0, 0, 0))
        palette.setColor(QPalette.ColorRole.Button, QColor(240, 240, 240))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(0, 0, 0))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
        palette.setColor(QPalette.ColorRole.Link, QColor(0, 120, 215))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(0, 120, 215))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))
        app.setPalette(palette)

        # Стили для светлой темы
        light_stylesheet = """
        QMainWindow, QDialog {
            background-color: #f0f0f0;
        }
        QGroupBox {
            border: 1px solid #ccc;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
            color: #333333;
            background-color: #ffffff;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
            color: #666666;
        }
        QPushButton {
            padding: 8px;
            border-radius: 5px;
            border: 1px solid #ccc;
            background-color: #f8f8f8;
            color: #333333;
        }
        QPushButton:hover {
            background-color: #e8e8e8;
            border: 1px solid #bbb;
        }
        QPushButton:pressed {
            background-color: #d8d8d8;
        }
        QPushButton:disabled {
            background-color: #eeeeee;
            color: #999999;
            border: 1px solid #ddd;
        }
        QLabel {
            color: #333333;
        }
        QProgressBar {
            border: 1px solid #ccc;
            border-radius: 3px;
            text-align: center;
            background-color: #ffffff;
        }
        QProgressBar::chunk {
            background-color: #4CAF50;
            border-radius: 3px;
        }
        QStatusBar {
            background-color: #f0f0f0;
            color: #666666;
        }
        QToolButton {
            color: #333333;
        }
        """
        app.setStyleSheet(light_stylesheet)
