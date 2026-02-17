from PyQt6.QtWidgets import QApplication

from src.utils.icon_manager import IconManager
from src.utils.settings import AppSettings
from src.utils.translator import Translator
from src.widgets.main_window import MainWindow
from src.widgets.theme_manager import ThemeManager
from src.utils.context import ApplicationContext


class MarkdownConverterApp:

    def __init__(self, argv):
        self.argv = argv
        self.app = QApplication(argv)

        self.ctx = self.create_application_context()

        self.app.setApplicationName("Markdown Converter")
        self.app.setOrganizationName("MarkdownConverter")
        self.app.setApplicationVersion("1.0.0")
        self.app.setStyle("Fusion")

        self.setup_theme()

        self.setup_icons()

    def create_application_context(self):
        settings = AppSettings()
        translator = Translator(settings)
        theme_manager = ThemeManager(settings)  # Теперь передаем settings

        return ApplicationContext(
            settings=settings,
            translator=translator,
            theme_manager=theme_manager,
            icon_manager=IconManager,
            app=self.app
        )

    def setup_icons(self):
        app_icon = self.ctx.icon_manager.create_svg_icon(
            self.ctx.icon_manager.get_app_icon_svg()
        )
        self.app.setWindowIcon(app_icon)

    def setup_theme(self):
        self.ctx.theme_manager.apply_theme(self.app)

    def get_all_icons(self):
        icons = self.ctx.icon_manager.get_all_icons()
        # Добавляем иконку темы с учетом текущих настроек
        icons['theme'] = self.ctx.get_theme_icon()
        return icons

    def create_main_window(self):
        return MainWindow(
            context=self.ctx,
            icons_dict=self.get_all_icons(),
            app_instance=self
        )

    def run(self):
        window = self.create_main_window()
        window.show()
        return self.app.exec()
