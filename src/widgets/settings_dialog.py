from PyQt6.QtWidgets import QHBoxLayout, QLabel, QComboBox, QGroupBox, QFormLayout, QPushButton, QVBoxLayout, QDialog

from src.utils.context import ApplicationContext


class SettingsDialog(QDialog):
    """Диалог настроек приложения"""

    def __init__(self, context: ApplicationContext, parent=None):
        super().__init__(parent)
        self.ctx = context
        self.setWindowTitle(self.ctx.translator.tr("settings"))
        self.setMinimumWidth(400)
        self.init_ui()
        self.load_settings()

    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout(self)

        lang_group = QGroupBox(self.ctx.translator.tr("language"))
        lang_layout = QFormLayout()
        self.lang_combo = QComboBox()
        for lang_code, lang_name in self.ctx.translator.get_available_languages():
            self.lang_combo.addItem(lang_name, lang_code)
        lang_layout.addRow(QLabel(self.ctx.translator.tr("language") + ":"), self.lang_combo)
        lang_group.setLayout(lang_layout)
        layout.addWidget(lang_group)

        theme_group = QGroupBox(self.ctx.translator.tr("theme"))
        theme_layout = QFormLayout()
        self.theme_combo = QComboBox()
        self.theme_combo.addItem(self.ctx.translator.tr("auto"), "auto")
        self.theme_combo.addItem(self.ctx.translator.tr("dark"), "dark")
        self.theme_combo.addItem(self.ctx.translator.tr("light"), "light")
        theme_layout.addRow(QLabel(self.ctx.translator.tr("theme") + ":"), self.theme_combo)
        theme_group.setLayout(theme_layout)
        layout.addWidget(theme_group)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        self.cancel_btn = QPushButton(self.ctx.translator.tr("cancel"))
        self.save_btn = QPushButton(self.ctx.translator.tr("save"))
        self.save_btn.setDefault(True)
        button_layout.addWidget(self.cancel_btn)
        button_layout.addWidget(self.save_btn)
        layout.addLayout(button_layout)


        self.cancel_btn.clicked.connect(self.reject)
        self.save_btn.clicked.connect(self.accept)

    def load_settings(self):
        """Загружает текущие настройки"""
        current_lang = self.ctx.settings.get("language", "auto")
        current_theme = self.ctx.theme_manager.get_current_theme()

        index = self.lang_combo.findData(current_lang)
        if index >= 0:
            self.lang_combo.setCurrentIndex(index)

        index = self.theme_combo.findData(current_theme)
        if index >= 0:
            self.theme_combo.setCurrentIndex(index)

    def get_selected_language(self):
        """Возвращает выбранный язык"""
        return self.lang_combo.currentData()

    def get_selected_theme(self):
        """Возвращает выбранную тему"""
        return self.theme_combo.currentData()
