import json
import sys
from pathlib import Path


class AppSettings:

    def __init__(self, app_name="MarkdownConverter"):
        self.app_name = app_name
        self.app_dir = self.get_app_directory()
        self.app_dir.mkdir(parents=True, exist_ok=True)
        self.config_file = self.app_dir / "config.json"
        self.config = self.load_or_create_config()
        print(f"✓ Настройки хранятся в: {self.app_dir}")
    def get_app_directory(self):
        if getattr(sys, 'frozen', False):
            # Запущено как исполняемый файл (PyInstaller)
            base_dir = Path(sys.executable).parent
        else:
            # Запущено как скрипт Python
            base_dir = Path(__file__).parent.parent.parent
        return base_dir / "data"

    def load_or_create_config(self):
        # Минимальные необходимые настройки
        default_config = {
            "language": "auto",  # Язык интерфейса
            "theme": "auto",  # Тема (светлая/темная)
            "window_geometry": None,  # Геометрия окна (положение и размер)
            "window_state": None  # Состояние окна (максимизировано и т.д.)
        }

        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
                    valid_keys = ["language", "theme", "window_geometry", "window_state"]
                    for key in valid_keys:
                        if key in user_config:
                            if key in ["window_geometry", "window_state"]:
                                value = user_config[key]
                                if value is None or isinstance(value, str):
                                    default_config[key] = value
                                else:
                                    default_config[key] = None
                            else:
                                default_config[key] = user_config[key]

            except (json.JSONDecodeError, Exception) as e:
                print(f"⚠ Конфиг поврежден, создаем новый: {e}")
                self.save_config(default_config)
                return default_config

        if not self.config_file.exists():
            self.save_config(default_config)

        return default_config

    def save_config(self, config=None):
        """Сохраняет конфигурацию в файл"""
        if config:
            self.config = config
        try:
            config_to_save = self.config.copy()
            for key in ["window_geometry", "window_state"]:
                if key in config_to_save:
                    value = config_to_save[key]
                    if value is None or isinstance(value, str):
                        # Все ок
                        pass

                    else:
                        config_to_save[key] = None
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config_to_save, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"✗ Ошибка сохранения конфига: {e}")
            return False

    def get(self, key, default=None):
        """Получает значение настройки"""
        return self.config.get(key, default)

    def set(self, key, value):
        """Устанавливает значение настройки"""
        valid_keys = ["language", "theme", "window_geometry", "window_state"]
        if key in valid_keys:
            if key in ["window_geometry", "window_state"]:
                if value is None or isinstance(value, str):
                    self.config[key] = value

                else:
                    print(f"⚠ Некорректное значение для {key}: {type(value)}")
                    self.config[key] = None
            else:
                self.config[key] = value
            self.save_config()

        else:
            print(f"⚠ Попытка сохранить недопустимую настройку: {key}")

    def get_path(self):
        """Возвращает путь к директории настроек"""
        return str(self.app_dir)

