from PyQt6.QtGui import QIcon, QPixmap, QPainter
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtCore import Qt, QByteArray


class IconManager:
    @staticmethod
    def get_app_icon_svg():
        return '''<?xml version="1.0" encoding="utf-8"?>
    <svg fill="#c0c0c0" width="800px" height="800px" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <path d="M14.481 14.015c-.238 0-.393.021-.483.042v3.089c.091.021.237.021.371.021.966.007 1.597-.525 1.597-1.653.007-.981-.568-1.499-1.485-1.499z"/> <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm-2.934 15.951-.07-1.807a53.142 53.142 0 0 1-.042-1.94h-.021a26.098 26.098 0 0 1-.525 1.828l-.574 1.842H9l-.504-1.828a21.996 21.996 0 0 1-.428-1.842h-.013c-.028.638-.049 1.366-.084 1.954l-.084 1.793h-.988L7.2 13.23h1.422l.462 1.576c.147.546.295 1.135.399 1.688h.021a39.87 39.87 0 0 1 .448-1.694l.504-1.569h1.394l.26 4.721h-1.044zm5.25-.56c-.498.413-1.253.609-2.178.609a9.27 9.27 0 0 1-1.212-.07v-4.636a9.535 9.535 0 0 1 1.443-.099c.896 0 1.478.161 1.933.505.49.364.799.945.799 1.778 0 .904-.33 1.528-.785 1.913zM14 9h-1V4l5 5h-4z"/> </svg>'''

    @staticmethod
    def get_success_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="256" height="256" viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"> <defs> <radialGradient id="successGrad" cx="50%" cy="50%" r="50%" fx="50%" fy="50%"> <stop offset="0%" style="stop-color:#4CAF50;stop-opacity:1" /> <stop offset="100%" style="stop-color:#2E7D32;stop-opacity:1" /> </radialGradient> </defs> <circle cx="128" cy="128" r="112" fill="url(#successGrad)"/> <path d="M80 136 L112 168 L176 104" stroke="white" stroke-width="24" stroke-linecap="round" stroke-linejoin="round" fill="none"/> </svg>'''

    @staticmethod
    def get_error_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="256" height="256" viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"> <defs> <radialGradient id="errorGrad" cx="50%" cy="50%" r="50%" fx="50%" fy="50%"> <stop offset="0%" style="stop-color:#f44336;stop-opacity:1" /> <stop offset="100%" style="stop-color:#c62828;stop-opacity:1" /> </radialGradient> </defs> <circle cx="128" cy="128" r="112" fill="url(#errorGrad)"/> <path d="M80 80 L176 176 M176 80 L80 176" stroke="white" stroke-width="24" stroke-linecap="round"/> </svg>'''

    @staticmethod
    def get_info_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="256" height="256" viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"> <defs> <radialGradient id="infoGrad" cx="50%" cy="50%" r="50%" fx="50%" fy="50%"> <stop offset="0%" style="stop-color:#2196F3;stop-opacity:1" /> <stop offset="100%" style="stop-color:#0D47A1;stop-opacity:1" /> </radialGradient> </defs> <circle cx="128" cy="128" r="112" fill="url(#infoGrad)"/> <text x="128" y="160" text-anchor="middle" font-family="Arial, sans-serif" font-size="96" fill="white" font-weight="bold">i</text> </svg>'''

    @staticmethod
    def get_sun_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="24" height="24" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <circle cx="12" cy="12" r="5.5" fill="#FFD700" stroke="#FFA500" stroke-width="0.5"/> <line x1="12" y1="3" x2="12" y2="5" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="12" y1="19" x2="12" y2="21" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="3" y1="12" x2="5" y2="12" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="19" y1="12" x2="21" y2="12" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="5.64" y1="5.64" x2="7.05" y2="7.05" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="16.95" y1="16.95" x2="18.36" y2="18.36" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="5.64" y1="18.36" x2="7.05" y2="16.95" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> <line x1="16.95" y1="7.05" x2="18.36" y2="5.64" stroke="#FFA500" stroke-width="1.5" stroke-linecap="round"/> </svg>'''

    @staticmethod
    def get_moon_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="24" height="24" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <path d="M12 3c-4.97 0-9 4.03-9 9s4.03 9 9 9 9-4.03 9-9c0-.46-.04-.92-.1-1.36-.98.36-2.05.56-3.15.56-5.23 0-9.47-4.24-9.47-9.47 0-1.1.2-2.17.56-3.15C3.92 3.04 3.46 3 3 3z" fill="#FFD700" stroke="#FFA500" stroke-width="0.5"/> </svg>'''

    @staticmethod
    def get_settings_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="24" height="24" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58c.18-.14.23-.41.12-.61l-1.92-3.32c-.12-.22-.37-.29-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54c-.04-.24-.24-.41-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58c-.18.14-.23.41-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z" fill="currentColor"/> </svg>'''

    @staticmethod
    def get_language_icon_svg():
        return '''<?xml version="1.0" encoding="UTF-8"?>
    <svg width="24" height="24" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"> <path d="M12.87 15.07l-2.54-2.51.03-.03c1.74-1.94 2.98-4.17 3.71-6.53H17V4h-7V2H8v2H1v1.99h11.17C11.5 7.92 10.44 9.75 9 11.35 8.07 10.32 7.3 9.19 6.69 8h-2c.73 1.63 1.73 3.17 2.98 4.56l-5.09 5.02L4 19l5-5 3.11 3.11.76-2.04zM18.5 10h-2L12 22h2l1.12-3h4.75L21 22h2l-4.5-12zm-2.62 7l1.62-4.33L19.12 17h-3.24z" fill="currentColor"/> </svg>'''

    @staticmethod
    def create_svg_icon(svg_content, size=64):
        renderer = QSvgRenderer(QByteArray(svg_content.encode('utf-8')))
        if renderer.isValid():
            icon = QIcon()
            sizes = [16, 24, 32, 48, 64, 128, 256]
            for sz in sizes:
                pixmap = QPixmap(sz, sz)
                pixmap.fill(Qt.GlobalColor.transparent)
                painter = QPainter(pixmap)
                renderer.render(painter)
                painter.end()
                icon.addPixmap(pixmap)
            return icon
        else:
            return IconManager.create_fallback_icon()

    @staticmethod
    def create_fallback_icon():
        pixmap = QPixmap(64, 64)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(Qt.GlobalColor.green)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(0, 0, 64, 64)
        painter.end()
        return QIcon(pixmap)

    @staticmethod
    def get_all_icons():
        return {
            'app': IconManager.create_svg_icon(IconManager.get_app_icon_svg()),
            'success': IconManager.create_svg_icon(IconManager.get_success_icon_svg()),
            'error': IconManager.create_svg_icon(IconManager.get_error_icon_svg()),
            'info': IconManager.create_svg_icon(IconManager.get_info_icon_svg()),
            'settings': IconManager.create_svg_icon(IconManager.get_settings_icon_svg()),
            'language': IconManager.create_svg_icon(IconManager.get_language_icon_svg())
        }

    @staticmethod
    def get_theme_icon_svg(theme_name="auto", is_dark=False):
        if theme_name == "dark" or (theme_name == "auto" and is_dark):
            return IconManager.get_moon_icon_svg()
        else:  # light или auto в светлой теме
            return IconManager.get_sun_icon_svg()

    @staticmethod
    def create_theme_icon(theme_name="auto", is_dark=False, size=24):
        svg = IconManager.get_theme_icon_svg(theme_name, is_dark)
        return IconManager.create_svg_icon(svg, size)
