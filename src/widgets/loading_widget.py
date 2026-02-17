from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtCore import Qt, QTimer, QRectF
from PyQt6.QtGui import QPainter, QColor, QPen


class LoadingSpinner(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.angle = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_angle)
        self.color = QColor(76, 175, 80)
        self.setFixedSize(40, 40)  # Меньше размер

    def start(self):
        self.timer.start(30)

    def stop(self):
        self.timer.stop()
        self.angle = 0
        self.update()

    def update_angle(self):
        self.angle = (self.angle + 15) % 360
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Прозрачный фон
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)

        # Тонкое перо
        pen = QPen(self.color)
        pen.setWidth(3)  # Еще тоньше
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)

        # Маленькая дуга в центре
        margin = 6  # Больший отступ от краев
        size = min(self.width(), self.height()) - 2 * margin
        x = margin
        y = margin
        rect = QRectF(x, y, size, size)

        # Дуга 180 градусов - точно не вылезет
        start_angle = (self.angle * 16) % (360 * 16)
        span_angle = 180 * 16
        painter.drawArc(rect, start_angle, span_angle)


class LoadingWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(10)  # Добавим отступ между элементами

        # Контейнер для спиннера с центрированием
        spinner_container = QWidget()
        spinner_layout = QHBoxLayout(spinner_container)
        spinner_layout.setContentsMargins(0, 0, 0, 0)
        self.spinner = LoadingSpinner()
        spinner_layout.addStretch()
        spinner_layout.addWidget(self.spinner)
        spinner_layout.addStretch()

        # Текст
        self.text_label = QLabel("Processing...")
        self.text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.text_label.setStyleSheet("""
            font-size: 14px;
            font-weight: bold;
            color: #666;
        """)

        # Дополнительная информация
        self.details_label = QLabel("")
        self.details_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.details_label.setStyleSheet("""
            font-size: 12px;
            color: #888;
            margin-top: 2px;
        """)
        layout.addWidget(spinner_container)
        layout.addWidget(self.text_label)
        layout.addWidget(self.details_label)
        self.setVisible(False)

    def start(self, message="Processing...", details=""):
        self.text_label.setText(message)
        self.details_label.setText(details)
        self.spinner.start()
        self.setVisible(True)

    def stop(self):
        self.spinner.stop()
        self.setVisible(False)

    def update_message(self, message, details=""):
        self.text_label.setText(message)
        if details:
            self.details_label.setText(details)


class AnimatedLabel(QLabel):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.dots = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_dots)
        self.base_text = ""

    def start(self, text):
        self.base_text = text
        self.dots = 0
        self.timer.start(500)  # мс
        self.update_text()

    def stop(self):
        self.timer.stop()
        self.setText("")
        self.dots = 0

    def update_dots(self):
        self.dots = (self.dots + 1) % 4
        self.update_text()

    def update_text(self):
        dots_text = "." * self.dots
        self.setText(f"{self.base_text}{dots_text}")

