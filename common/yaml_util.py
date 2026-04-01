import os
import yaml
from config.base_path import BASE_DIR


class YamlUtil:
    @staticmethod
    def read_yaml(folder, filename):
        file_path = os.path.join(BASE_DIR, folder, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
