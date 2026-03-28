import json
from pathlib import Path


class JsonLoader:

    def load(self, path: str):
        file_path = Path(path)

        if not file_path.exists():
            raise FileNotFoundError(f"Config file not found: {path}")

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)