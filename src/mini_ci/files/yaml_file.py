import os

import yaml

from .decorators import logged
from .exceptions import FileCorrupted, FileNotFound


class YamlFile:
    @logged(FileNotFound, "file")
    def __init__(self, path):
        if not os.path.isfile(path):
            raise FileNotFound(path)
        self.path = path

    @logged(FileCorrupted, "console")
    def read(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                return yaml.safe_load(f)
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as e:
            raise FileCorrupted(f"{self.path}: {e}") from e

    @logged(FileCorrupted, "console")
    def write(self, data):
        try:
            with open(self.path, "w", encoding="utf-8") as f:
                yaml.safe_dump(data, f, allow_unicode=True)
        except (OSError, yaml.YAMLError) as e:
            raise FileCorrupted(f"{self.path}: {e}") from e

    @logged(FileCorrupted, "console")
    def append(self, data):
        """Append to the existing content (a new YAML document is added at the end of the file)."""
        try:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write("---\n")
                yaml.safe_dump(data, f, allow_unicode=True)
        except (OSError, yaml.YAMLError) as e:
            raise FileCorrupted(f"{self.path}: {e}") from e

    @logged(FileCorrupted, "console")
    def read_all(self):
        """Read every YAML document in the file (after append)."""
        try:
            with open(self.path, encoding="utf-8") as f:
                return list(yaml.safe_load_all(f))
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as e:
            raise FileCorrupted(f"{self.path}: {e}") from e
