from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QDragEnterEvent, QDropEvent

from src.utils.context import ApplicationContext


class FileDropArea(QWidget):

    file_dropped = pyqtSignal(str)

    def __init__(self, context: ApplicationContext):
        super().__init__()
        self.ctx = context
        self.setAcceptDrops(True)
        self.init_ui()
        self.set_drag_active(False)

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        self.label = QLabel(self.ctx.translator.tr("drag_drop"))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("""
            font-size: 16px;
            color: #666;
            padding: 30px;
            border: 3px dashed #ccc;
            border-radius: 10px;
        """)
        layout.addWidget(self.label)

    def set_drag_active(self, active):
        if active:
            self.label.setStyleSheet("""
                font-size: 16px;
                color: #2196F3;
                padding: 30px;
                border: 3px dashed #2196F3;
                border-radius: 10px;
                background-color: #E3F2FD;
            """)
        else:
            self.label.setStyleSheet("""
                font-size: 16px;
                color: #666;
                padding: 30px;
                border: 3px dashed #ccc;
                border-radius: 10px;
            """)

    def update_text(self, text):
        self.label.setText(text)

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.set_drag_active(True)

    def dragLeaveEvent(self, event):
        self.set_drag_active(False)

    def dropEvent(self, event: QDropEvent):
        self.set_drag_active(False)
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if urls:
                # Берем только первый файл
                file_path = urls[0].toLocalFile()
                if file_path:
                    self.file_dropped.emit(file_path)
                    event.acceptProposedAction()

