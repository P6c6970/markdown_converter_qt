import ctypes
import os
from pathlib import Path

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QMessageBox,
    QGroupBox, QGridLayout, QToolButton, QMenu
)
from PyQt6.QtCore import pyqtSignal, QAbstractNativeEventFilter, QByteArray
from PyQt6.QtGui import QAction, QIcon

from src.utils.context import ApplicationContext
from src.utils.icon_manager import IconManager
from src.widgets.file_drop_area import FileDropArea
from src.widgets.converter_thread import ConverterThread
from src.widgets.loading_widget import LoadingWidget, AnimatedLabel
from src.widgets.settings_dialog import SettingsDialog


class WinEventFilter(QAbstractNativeEventFilter):
    """Фильтр нативных событий Windows"""

    def __init__(self, window):
        super().__init__()
        self.window = window

    def nativeEventFilter(self, eventType, message):
        """Фильтрует нативные события"""
        try:
            msg = ctypes.wintypes.MSG.from_address(message.__int__())
            # WM_NCLBUTTONDBLCLK = 0x00A3
            # WM_NCRBUTTONDBLCLK = 0x00A6
            # WM_NCLBUTTONDOWN = 0x00A1 (клик в неклиентской области)
            if msg.message in [0x00A3, 0x00A6, 0x00A1]:
                # Проверяем, клик ли это по иконке (HTICON = 3)
                if msg.wParam == 3:
                    return True, 0  # Игнорируем клик по иконке
        except:
            pass
        return False, 0


class MainWindow(QMainWindow):
    conversion_started = pyqtSignal(str)
    conversion_progress = pyqtSignal(int, str)
    conversion_finished = pyqtSignal(str, str)  # Теперь передаем и результат
    conversion_error = pyqtSignal(str)

    def __init__(self, context: ApplicationContext, icons_dict, app_instance):
        super().__init__()
        self.ctx = context  # Сохраняем контекст
        self.icons = icons_dict
        self.app_instance = app_instance

        self.current_file = None
        self.current_file_dir = None
        self.converter_thread = None
        self.current_output_path = None

        # Устанавливаем иконку окна
        if 'app' in self.icons:
            self.setWindowIcon(self.icons['app'])

        # Устанавливаем фильтр событий Windows
        self.win_event_filter = WinEventFilter(self)
        self.app_instance.app.installNativeEventFilter(self.win_event_filter)
        self.init_ui()
        self.setup_connections()
        self.load_settings()
        self.retranslate_ui()  # Переводим интерфейс

    def init_ui(self):
        self.setMinimumSize(600, 500)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)

        # 1. Верхняя панель
        top_layout = QHBoxLayout()
        self.title_label = QLabel()
        self.title_label.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            qproperty-alignment: AlignLeft;
        """)

        # Панель инструментов справа
        tool_layout = QHBoxLayout()
        tool_layout.setSpacing(5)

        # # Кнопка настроек
        # self.settings_btn = QToolButton()
        # self.settings_btn.setFixedSize(40, 40)
        # if 'settings' in self.icons:
        #     self.settings_btn.setIcon(self.icons['settings'])

        # Кнопка языка
        self.lang_btn = QToolButton()
        self.lang_btn.setFixedSize(40, 40)
        if 'language' in self.icons:
            self.lang_btn.setIcon(self.icons['language'])

        # Кнопка темы

        self.theme_btn = QToolButton()
        self.theme_btn.setFixedSize(40, 40)
        if 'theme' in self.icons:
            self.theme_btn.setIcon(self.icons['theme'])

        # Стили для кнопок
        button_style = """
            QToolButton {
                border: 1px solid transparent;
                border-radius: 5px;
                background-color: transparent;
            }
            QToolButton:hover {
                border: 1px solid #888;
                background-color: rgba(255, 255, 255, 0.1);
            }
            QToolButton:pressed {
                background-color: rgba(255, 255, 255, 0.2);
            }
        """

        # for btn in [self.settings_btn, self.lang_btn, self.theme_btn]:
        for btn in [self.lang_btn, self.theme_btn]:
            btn.setStyleSheet(button_style)

        # tool_layout.addWidget(self.settings_btn)
        tool_layout.addWidget(self.lang_btn)
        tool_layout.addWidget(self.theme_btn)
        top_layout.addWidget(self.title_label)
        top_layout.addStretch()
        top_layout.addLayout(tool_layout)
        main_layout.addLayout(top_layout)

        # 2. Область перетаскивания
        self.drop_area = FileDropArea(context=self.ctx)
        self.drop_area.setMinimumHeight(150)
        main_layout.addWidget(self.drop_area)

        # 3. Информация о файле
        self.file_group = QGroupBox()
        file_layout = QGridLayout()
        self.path_label = QLabel()
        self.file_path_label = QLabel(self.ctx.translator.tr("no_file_selected"))
        self.file_path_label.setWordWrap(True)
        self.size_label = QLabel()
        self.file_size_label = QLabel("")
        file_layout.addWidget(self.path_label, 0, 0)
        file_layout.addWidget(self.file_path_label, 0, 1)
        file_layout.addWidget(self.size_label, 1, 0)
        file_layout.addWidget(self.file_size_label, 1, 1)
        self.file_group.setLayout(file_layout)
        main_layout.addWidget(self.file_group)

        # 4. Виджет загрузки
        self.loading_widget = LoadingWidget()
        main_layout.addWidget(self.loading_widget)

        # 5. Основные кнопки
        button_layout = QHBoxLayout()
        self.select_file_btn = QPushButton()
        self.select_file_btn.setMinimumHeight(40)
        self.convert_btn = QPushButton()
        self.convert_btn.setMinimumHeight(40)
        self.convert_btn.setEnabled(False)
        self.convert_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
        """)
        self.clear_btn = QPushButton()
        self.clear_btn.setMinimumHeight(40)
        button_layout.addWidget(self.select_file_btn)
        button_layout.addWidget(self.convert_btn)
        button_layout.addWidget(self.clear_btn)
        main_layout.addLayout(button_layout)
        main_layout.addStretch()

        # 6. Статус бар с анимированной меткой
        self.status_bar = self.statusBar()
        self.status_label = AnimatedLabel()
        self.status_bar.addPermanentWidget(self.status_label)

    def retranslate_ui(self):
        self.setWindowTitle(self.ctx.translator.tr("app_title"))
        self.title_label.setText("📄 " + self.ctx.translator.tr("app_title"))
        self.select_file_btn.setText(self.ctx.translator.tr("select_file"))
        self.convert_btn.setText(self.ctx.translator.tr("convert"))
        self.clear_btn.setText(self.ctx.translator.tr("clear"))

        # self.settings_btn.setToolTip(tr("settings"))

        self.lang_btn.setToolTip(self.ctx.translator.tr("language"))
        self.theme_btn.setToolTip(self.ctx.translator.tr("theme_toggle"))
        self.file_group.setTitle(self.ctx.translator.tr("selected_file"))
        self.path_label.setText(self.ctx.translator.tr("path"))
        self.size_label.setText(self.ctx.translator.tr("size"))

        # Обновляем текст в области перетаскивания
        if hasattr(self, 'drop_area'):
            self.drop_area.update_text(self.ctx.translator.tr("drag_drop"))

        if not self.current_file:
            self.file_path_label.setText(self.ctx.translator.tr("no_file_selected"))

        self.status_bar.showMessage(self.ctx.translator.tr("ready"))

    def setup_connections(self):
        self.select_file_btn.clicked.connect(self.select_file)
        self.convert_btn.clicked.connect(self.start_conversion)
        self.clear_btn.clicked.connect(self.clear_all)
        self.theme_btn.clicked.connect(self.toggle_theme)

        # self.settings_btn.clicked.connect(self.show_settings)

        # Меню для кнопки языка
        self.setup_language_menu()
        self.drop_area.file_dropped.connect(self.handle_dropped_file)
        self.conversion_started.connect(self.on_conversion_started)
        self.conversion_progress.connect(self.on_conversion_progress)
        self.conversion_finished.connect(self.on_conversion_finished)
        self.conversion_error.connect(self.on_conversion_error)

    def setup_language_menu(self):
        self.lang_menu = QMenu(self)
        for lang_code, lang_name in self.ctx.translator.get_available_languages():
            action = QAction(lang_name, self)
            action.setData(lang_code)
            action.triggered.connect(self.change_language)
            self.lang_menu.addAction(action)
        self.lang_btn.setMenu(self.lang_menu)
        self.lang_btn.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)

    def change_language(self):
        action = self.sender()
        if action:
            lang_code = action.data()
            self.ctx.translator.set_language(lang_code)
            self.retranslate_ui()  # Обновляем интерфейс
            # Показываем уведомление
            self.status_bar.showMessage(
                self.ctx.translator.tr("language_changed", lang=lang_code.upper()),
                3000
            )

    def show_settings(self):
        dialog = SettingsDialog(self.ctx.settings, self.ctx.translator, self.ctx.theme_manager, self)
        # Запоминаем текущие настройки ДО открытия диалога
        old_lang = self.ctx.settings.get("language", "auto")
        old_theme = self.ctx.settings.get("theme", "auto")
        if dialog.exec():
            # Получаем новые настройки
            new_lang = dialog.get_selected_language()
            new_theme = dialog.get_selected_theme()
            # Применяем изменения если они отличаются от старых
            lang_changed = new_lang != old_lang
            theme_changed = new_theme != old_theme
            if lang_changed or theme_changed:
                # Сохраняем новые настройки
                if lang_changed:
                    self.ctx.settings.set("language", new_lang)
                    self.ctx.translator.set_language(new_lang)
                    self.retranslate_ui()  # Обновляем интерфейс немедленно
                    # Обновляем меню языка (если нужно)
                    self.update_language_menu()
                if theme_changed:
                    self.ctx.settings.set("theme", new_theme)
                    # Применяем тему немедленно
                    self.ctx.theme_manager.apply_theme(self.app_instance.app)
                    # Обновляем иконку темы
                    self.update_theme_icon()

                # Показываем уведомление
                changes = []
                if lang_changed:
                    changes.append(f"language={new_lang}")
                if theme_changed:
                    changes.append(f"theme={new_theme}")
                self.status_bar.showMessage(
                    self.ctx.translator.tr("settings_applied", changes=', '.join(changes)),
                    3000
                )
            else:
                self.status_bar.showMessage("No changes made", 2000)

    def update_language_menu(self):
        # Обновляем текст пунктов меню
        for i in range(self.lang_menu.actions().count()):
            action = self.lang_menu.actions()[i]
            lang_code = action.data()
            # Находим название языка в списке переводчика
            for code, name in self.ctx.translator.get_available_languages():
                if code == lang_code:
                    action.setText(name)
                    break

    def update_theme_icon(self):
        theme_icon = self.ctx.get_theme_icon()
        self.theme_btn.setIcon(theme_icon)
        self.icons['theme'] = theme_icon

    def toggle_theme(self):
        new_theme = self.ctx.theme_manager.toggle_theme()
        self.ctx.theme_manager.apply_theme(self.app_instance.app)
        self.update_theme_icon()
        self.status_bar.showMessage(self.ctx.translator.tr("theme_changed", theme=new_theme), 3000)

    def load_settings(self):
        last_dir = self.ctx.settings.get("last_directory", "")
        if last_dir and os.path.exists(last_dir):
            self.last_directory = last_dir
        else:
            self.last_directory = str(Path.home())
        saved_geometry = self.ctx.settings.get("window_geometry")
        saved_state = self.ctx.settings.get("window_state")
        if saved_geometry:
            try:
                if isinstance(saved_geometry, str):
                    self.restoreGeometry(QByteArray.fromHex(saved_geometry.encode()))
            except Exception as e:
                print(f"⚠️ Не удалось восстановить геометрию: {e}")
        if saved_state:
            try:
                if isinstance(saved_state, str):
                    self.restoreState(QByteArray.fromHex(saved_state.encode()))
            except Exception as e:
                print(f"⚠️ Не удалось восстановить состояние: {e}")

    def select_file(self):
        # Начинаем с домашней директории или последнего места
        start_dir = str(Path.home())
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            self.ctx.translator.tr("select_file"),
            start_dir,  # Всегда домашняя директория
            "All Supported Files (*.docx *.pdf *.html *.htm *.txt *.jpg *.jpeg *.png *.bmp *.md);;"
            "Word Documents (*.docx);;PDF Files (*.pdf);;"
            "HTML Files (*.html *.htm);;Images (*.jpg *.jpeg *.png *.bmp);;"
            "Text Files (*.txt);;Markdown Files (*.md);;All Files (*.*)"
        )
        if file_path:
            self.handle_file_selection(file_path)

    def handle_dropped_file(self, file_path):
        self.handle_file_selection(file_path)

    def handle_file_selection(self, file_path):
        try:
            # Проверяем, не является ли файл уже Markdown
            if file_path.lower().endswith('.md'):
                self.show_markdown_warning(file_path)
                return
            self.current_file = file_path
            self.file_path_label.setText(file_path)
            size = os.path.getsize(file_path)
            size_str = self.format_file_size(size)
            self.file_size_label.setText(size_str)
            # Сохраняем директорию файла для сохранения
            self.current_file_dir = os.path.dirname(file_path)
            self.convert_btn.setEnabled(True)
            self.status_bar.showMessage(f"{self.ctx.translator.tr('selected_file')}: {os.path.basename(file_path)}")
        except Exception as e:
            QMessageBox.critical(self, self.ctx.translator.tr("error"),
                                 self.ctx.translator.tr("cannot_read_file", error=str(e))
                                 )

    def show_markdown_warning(self, file_path):
        self.show_message_box(
            self.ctx.translator.tr("file_is_already_markdown"),
            self.ctx.translator.tr("markdown_file_warning", filename=os.path.basename(file_path)),
            'info'
        )
        self.clear_all()

    def format_file_size(self, size):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"

    def start_conversion(self):

        if not self.current_file or not os.path.exists(self.current_file):
            QMessageBox.warning(self,
                                self.ctx.translator.tr("warning"),
                                self.ctx.translator.tr("select_valid_file"))
            return

        # Берем имя файла без расширения
        base_name = os.path.splitext(os.path.basename(self.current_file))[0]
        default_filename = f"{base_name}.md"
        # Начинаем с папки, где лежит исходный файл
        start_dir = self.current_file_dir if hasattr(self, 'current_file_dir') else str(Path.home())

        save_path, _ = QFileDialog.getSaveFileName(
            self,
            self.ctx.translator.tr("save_file"),
            os.path.join(start_dir, default_filename),  # ✅ Папка файла + имя.md
            "Markdown Files (*.md);;Text Files (*.txt);;All Files (*.*)"
        )

        if not save_path:
            return

        # Если пользователь не указал расширение, добавляем .md
        if not os.path.splitext(save_path)[1]:
            save_path += ".md"

        self.current_output_path = save_path
        self.converter_thread = ConverterThread(self.current_file, save_path)
        self.converter_thread.started.connect(
            lambda: self.conversion_started.emit(self.current_file)
        )
        self.converter_thread.progress.connect(self.conversion_progress.emit)
        self.converter_thread.finished.connect(
            lambda path, result: self.conversion_finished.emit(path, result)
        )
        self.converter_thread.error.connect(self.conversion_error.emit)
        self.converter_thread.start()

    def on_conversion_started(self, file_path):
        # Отключаем кнопки
        self.convert_btn.setEnabled(False)
        self.select_file_btn.setEnabled(False)
        self.clear_btn.setEnabled(False)

        # Показываем анимацию загрузки
        filename = os.path.basename(file_path)
        self.loading_widget.start(
            self.ctx.translator.tr("converting") + "...",
            f"{filename}"
        )
        # Анимированный статус
        self.status_label.start(self.ctx.translator.tr("processing"))

    def on_conversion_progress(self, value, message):
        # Обновляем сообщение в виджете загрузки
        self.loading_widget.update_message(
            self.ctx.translator.tr("processing"),
            message
        )
        # Обновляем статус бар
        self.status_bar.showMessage(message)

    def on_conversion_finished(self, save_path, result):
        # Останавливаем анимации
        self.loading_widget.stop()
        self.status_label.stop()

        # Включаем кнопки
        self.convert_btn.setEnabled(True)
        self.select_file_btn.setEnabled(True)
        self.clear_btn.setEnabled(True)

        # Проверяем результат
        if not result or len(result.strip()) == 0:
            if os.path.exists(save_path):
                os.remove(save_path)
            self.show_message_box(
                self.ctx.translator.tr("error"),
                self.ctx.translator.tr("empty_file"),
                'error'
            )
            self.status_bar.showMessage(self.ctx.translator.tr("conversion_failed"))
            self.clear_all()
            return

        # Проверяем размер сохраненного файла
        if os.path.exists(save_path):
            file_size = os.path.getsize(save_path)
            if file_size == 0:
                os.remove(save_path)
                self.show_message_box(
                    self.ctx.translator.tr("error"),
                    self.ctx.translator.tr("empty_file"),
                    'error'
                )
                self.status_bar.showMessage(self.ctx.translator.tr("conversion_failed"))
                self.clear_all()
                return

        # Показываем уведомление об успехе
        self.show_message_box(
            self.ctx.translator.tr("success"),
            f"✅ {self.ctx.translator.tr('conversion_success')}\n\n"
            f"{self.ctx.translator.tr('file_saved')}:\n{save_path}\n\n"
            f"{self.ctx.translator.tr('size')}: {self.format_file_size(file_size)}",
            'success'
        )
        self.status_bar.showMessage(self.ctx.translator.tr("ready"))
        self.clear_all()

    def show_message_box(self, title, message, icon_type='info'):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        # Создаем иконку на лету, если ее нет в словаре
        if icon_type not in self.icons:
            if icon_type == 'success':
                icon = IconManager.create_svg_icon(IconManager.get_success_icon_svg())
            elif icon_type == 'error':
                icon = IconManager.create_svg_icon(IconManager.get_error_icon_svg())
            elif icon_type == 'info':
                icon = IconManager.create_svg_icon(IconManager.get_info_icon_svg())
            else:
                icon = QIcon()
            msg_box.setIconPixmap(icon.pixmap(64, 64))
        else:
            msg_box.setIconPixmap(self.icons[icon_type].pixmap(64, 64))

        msg_box.exec()

    def on_conversion_error(self, error_message):
        # Останавливаем анимации
        self.loading_widget.stop()
        self.status_label.stop()

        # Включаем кнопки
        self.convert_btn.setEnabled(True)
        self.select_file_btn.setEnabled(True)
        self.clear_btn.setEnabled(True)

        # Удаляем выходной файл если он был создан
        if hasattr(self, 'current_output_path') and self.current_output_path:
            if os.path.exists(self.current_output_path):
                try:
                    os.remove(self.current_output_path)
                except:
                    pass
        # Извлекаем понятное сообщение
        user_message = self.extract_user_message(error_message)
        self.show_message_box(
            self.ctx.translator.tr("error"),
            user_message,
            'error'
        )
        self.status_bar.showMessage(self.ctx.translator.tr("conversion_failed"))
        self.clear_all()

    def extract_user_message(self, error_message):
        lines = error_message.split('\n')
        # Ищем основные типы ошибок
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if "Формат файла не поддерживается" in line:
                return line
            elif "Could not convert stream" in line:
                return self.ctx.translator.tr("format_not_supported")
            elif "No converter found" in line:
                return self.ctx.translator.tr("converter_not_found")
            elif "Unable to read" in line or "not found" in line:
                return self.ctx.translator.tr("cannot_read_file_details")
        # Если не нашли специфичное сообщение, возвращаем первое
        for line in lines:
            if line and not line.startswith('Traceback') and not line.startswith('File'):
                return line.strip()
        return self.ctx.translator.tr("conversion_error")

    def clear_all(self):
        self.current_file = None
        self.current_file_dir = None
        self.current_output_path = None
        self.file_path_label.setText(self.ctx.translator.tr("no_file_selected"))
        self.file_size_label.setText("")
        self.convert_btn.setEnabled(False)

        # Гарантируем остановку всех анимаций
        self.loading_widget.stop()
        self.status_label.stop()

        # Очищаем статус бар
        self.status_bar.clearMessage()
        self.status_bar.showMessage(self.ctx.translator.tr("ready"))

    def closeEvent(self, event):
        # Сохраняем геометрию окна как hex строку
        geometry_data = self.saveGeometry().toHex().data()
        if geometry_data:
            self.ctx.settings.set("window_geometry", geometry_data.decode())
        # Сохраняем состояние окна как hex строку
        state_data = self.saveState().toHex().data()
        if state_data:
            self.ctx.settings.set("window_state", state_data.decode())
        if self.converter_thread and self.converter_thread.isRunning():
            self.converter_thread.quit()
            self.converter_thread.wait()
        event.accept()
