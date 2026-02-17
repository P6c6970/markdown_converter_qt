from markitdown import MarkItDown
from markitdown._exceptions import UnsupportedFormatException


class UniversalConverter:
    """Универсальный конвертер на основе MarkItDown"""
    def __init__(self, use_plugins=False):

        self.md_converter = MarkItDown(enable_plugins=use_plugins)

    def convert(self, input_path_or_url):
        """
        Конвертирует файл или URL в Markdown-текст

        Args:
            input_path_or_url: Путь к файлу или URL

        Returns:
            Текст в формате Markdown

        Raises:
            Exception: При ошибке конвертации
        """
        try:
            # Проверяем расширение файла для более информативного сообщения
            import os
            file_ext = os.path.splitext(input_path_or_url)[1].lower()

            # Отлавливаем UnsupportedFormatException отдельно
            result = self.md_converter.convert(input_path_or_url)

            return result.text_content
        except UnsupportedFormatException as e:
            error_msg = f"❌ Формат файла не поддерживается\n\n"
            if file_ext:
                error_msg += f"Файл с расширением '{file_ext}' не может быть сконвертирован.\n\n"
                error_msg += f"Поддерживаемые форматы: .pdf, .docx, .pptx, .xlsx, .html, .jpg, .png и другие.\n\n"
            error_msg += f"Рекомендации:\n"
            error_msg += f"1. Если это документ Word (.doc), сохраните его как .docx\n"
            error_msg += f"2. Проверьте корректность расширения файла\n"
            raise Exception(error_msg)

        except Exception as e:
            error_msg = f"❌ Ошибка конвертации:\n\n"
            error_msg += f"{str(e)}"
            raise Exception(error_msg)

