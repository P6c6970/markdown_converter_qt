import json
import locale
from pathlib import Path


class Translator:
    """Класс для перевода интерфейса"""

    def __init__(self, settings):
        self.settings = settings
        self.translations = {}
        self.current_lang = "auto"
        self.available_langs = ["en", "ru"] # пока так , "de", "fr", "es", "zh", "ja"]
        self.load_translations()
        self.system_lang = self.detect_system_language()
        self.set_language(self.settings.get("language", "auto"))

    def detect_system_language(self):
        """Определяет язык системы"""
        try:
            sys_locale = locale.getdefaultlocale()[0]
            if sys_locale:
                lang_code = sys_locale.split('_')[0].lower()
                if lang_code in self.available_langs:
                    return lang_code
        except:
            pass
        return "en"

    def load_translations(self):
        """Загружает переводы из JSON файлов"""
        translations_dir = Path(__file__).parent.parent / "translations"
        for lang in self.available_langs:
            lang_file = translations_dir / f"{lang}.json"
            if lang_file.exists():
                try:
                    with open(lang_file, 'r', encoding='utf-8') as f:
                        self.translations[lang] = json.load(f)
                except Exception as e:
                    print(f"⚠️ Ошибка загрузки перевода {lang}: {e}")
                    self.translations[lang] = {}
            else:
                self.create_default_translation(lang, lang_file)

    def create_default_translation(self, lang_code, file_path):
        """Создает дефолтный файл перевода"""
        default_translations = {
            "en": self.get_english_translations(),
            "ru": self.get_russian_translations(),
        }

        if lang_code in default_translations:
            self.translations[lang_code] = default_translations[lang_code]
            file_path.parent.mkdir(exist_ok=True)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(default_translations[lang_code], f, ensure_ascii=False, indent=2)

    def get_english_translations(self):
        return {
            # Основное окно
            "app_title": "File to Markdown Converter",
            "select_file": "📁 Select File",
            "convert": "⚡ Convert",
            "clear": "🗑️ Clear",
            "theme_toggle": "Toggle theme",
            "selected_file": "Selected File",
            "path": "Path:",
            "size": "Size:",
            "no_file_selected": "No file selected",
            "drag_drop": "📂 Drag & Drop files here\nor click 'Select File' button",
            "ready": "Ready",
            "converting": "Converting",
            "success": "Success",
            "error": "Error",
            "conversion_success": "File converted successfully!",
            "empty_file": "No content extracted from file",
            "unsupported_format": "Unsupported file format",
            "already_markdown": "File is already in Markdown format",
            "processing": "Processing",
            "warning": "Warning",

            # Диалог настроек
            "settings": "Settings",
            "language": "Language",
            "theme": "Theme",
            "auto": "Auto",
            "dark": "Dark",
            "light": "Light",
            "english": "English",
            "russian": "Russian",
            "save": "Save",
            "cancel": "Cancel",

            # Форматы файлов
            "supported_formats": "Supported formats:",
            "documents": "Documents:",
            "images": "Images:",
            "web": "Web & Text:",
            "other": "Other:",

            # Сообщения
            "file_saved": "File saved to:",
            "conversion_failed": "Conversion failed",
            "check_file": "Please check the file",
            "select_valid_file": "Please select a valid file",
            "save_file": "Save File",

            # Диалоги
            "file_is_already_markdown": "File is already Markdown",
            "markdown_file_warning": "📝 File '{filename}' is already a Markdown file.\n\nYou don't need to convert it — it's already in the right format.\n\nIf you need to change formatting, use a text editor.",

            # Статусы
            "language_changed": "Language changed to {lang}",
            "settings_applied": "Settings applied: {changes}",
            "no_changes_made": "No changes made",
            "theme_changed": "Theme changed to {theme}",

            # Ошибки
            "cannot_read_file": "Cannot read file: {error}",
            "format_not_supported": "❌ This file format is not supported.\n\nTry converting the file to a supported format (docx, pdf, html, etc.).",
            "converter_not_found": "❌ Converter for this format not found.\n\nThe file may be corrupted or have an unsupported extension.",
            "cannot_read_file_details": "❌ Unable to read file.\n\nMake sure the file exists and is not being used by other programs.",
            "conversion_error": "Error occurred while converting file.",
        }

    def get_russian_translations(self):
        return {
            # Основное окно
            "app_title": "Конвертер файлов в Markdown",
            "select_file": "📁 Выбрать файл",
            "convert": "⚡ Конвертировать",
            "clear": "🗑️ Очистить",
            "theme_toggle": "Сменить тему",
            "selected_file": "Выбранный файл",
            "path": "Путь:",
            "size": "Размер:",
            "no_file_selected": "Файл не выбран",
            "drag_drop": "📂 Перетащите файлы сюда\nили нажмите 'Выбрать файл'",
            "ready": "Готов",
            "converting": "Конвертация",
            "success": "Успех",
            "error": "Ошибка",
            "conversion_success": "Файл успешно сконвертирован!",
            "empty_file": "Не удалось извлечь содержимое файла",
            "unsupported_format": "Неподдерживаемый формат файла",
            "already_markdown": "Файл уже в формате Markdown",
            "processing": "Обработка",
            "warning": "Предупреждение",

            # Диалог настроек
            "settings": "Настройки",
            "language": "Язык",
            "theme": "Тема",
            "auto": "Авто",
            "dark": "Темная",
            "light": "Светлая",
            "english": "Английский",
            "russian": "Русский",
            "save": "Сохранить",
            "cancel": "Отмена",

            # Форматы файлов
            "supported_formats": "Поддерживаемые форматы:",
            "documents": "Документы:",
            "images": "Изображения:",
            "web": "Веб и текст:",
            "other": "Прочее:",

            # Сообщения
            "file_saved": "Файл сохранен в:",
            "conversion_failed": "Конвертация не удалась",
            "check_file": "Проверьте файл",
            "select_valid_file": "Выберите корректный файл",
            "save_file": "Сохранить файл",

            # Диалоги
            "file_is_already_markdown": "Файл уже является Markdown",
            "markdown_file_warning": "📝 Файл '{filename}' уже является Markdown-файлом.\n\nВам не нужно его конвертировать — он уже в нужном формате.\n\nЕсли нужно изменить форматирование, используйте текстовый редактор.",

            # Статусы
            "language_changed": "Язык изменен на {lang}",
            "settings_applied": "Настройки применены: {changes}",
            "no_changes_made": "Изменений не внесено",
            "theme_changed": "Тема изменена на {theme}",

            # Ошибки
            "cannot_read_file": "Не удалось прочитать файл: {error}",
            "format_not_supported": "❌ Этот формат файла не поддерживается.\n\nПопробуйте конвертировать файл в поддерживаемый формат (docx, pdf, html и т.д.).",
            "converter_not_found": "❌ Конвертер для этого формата не найден.\n\nФайл может быть поврежден или иметь неподдерживаемое расширение.",
            "cannot_read_file_details": "❌ Не удалось прочитать файл.\n\nУбедитесь, что файл существует и не используется другими программами.",
            "conversion_error": "Произошла ошибка при конвертации файла.",
        }

    def set_language(self, lang_code):
        if lang_code == "auto":
            self.current_lang = self.system_lang
        elif lang_code in self.available_langs:
            self.current_lang = lang_code
        else:
            self.current_lang = "en"  # Fallback

        # Сохраняем настройку
        self.settings.set("language", lang_code)

    def tr(self, key, default=None, **kwargs):
        if self.current_lang in self.translations:
            text = self.translations[self.current_lang].get(key, default or key)
        else:
            text = default or key

        # Заменяем подстановки типа {filename}, {lang} и т.д.
        if kwargs:
            try:
                text = text.format(**kwargs)
            except KeyError:
                pass  # Если ключ не найден, оставляем как есть

        return text

    def get_available_languages(self):
        return [
            ("auto", f"Auto ({self.system_lang.upper()})"),
            ("en", "English"),
            ("ru", "Русский"),
            # Можно добавить другие языки
        ]

    def get_current_language(self):
        return self.current_lang
