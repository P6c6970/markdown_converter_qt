import os
from PyQt6.QtCore import QThread, pyqtSignal

from src.utils.markitdown_converter import UniversalConverter


class ConverterThread(QThread):
    progress = pyqtSignal(int, str)
    finished = pyqtSignal(str, str)
    error = pyqtSignal(str)

    def __init__(self, input_path: str, output_path: str):
        super().__init__()
        self.input_path = input_path
        self.output_path = output_path
        self._is_cancelled = False

    def run(self):
        try:
            self.progress.emit(10, "Initializing converter...")
            converter = UniversalConverter()
            self.progress.emit(30, "Analyzing file format...")
            file_ext = os.path.splitext(self.input_path)[1].lower()
            if file_ext:
                self.progress.emit(40, f"Converting {file_ext} file...")
            else:
                self.progress.emit(40, "Converting file...")
            result = converter.convert(self.input_path)
            self.progress.emit(80, "Saving result...")
            self.save_result(result)
            self.progress.emit(100, "Conversion complete!")
            self.finished.emit(self.output_path, result)

        except Exception as e:
            error_msg = str(e)
            self.error.emit(error_msg)

    def save_result(self, content: str):
        output_dir = os.path.dirname(self.output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        with open(self.output_path, 'w', encoding='utf-8') as f:
            f.write(content)

    def cancel(self):
        self._is_cancelled = True

