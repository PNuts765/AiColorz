import json
from pathlib import Path

from app.models.character import Character


class CharacterService:
    def __init__(self):
        self._official = []
        self._custom = []

        self.load_characters()

    def load_characters(self):
        data_file = Path("assets/data/characters.json")

        if not data_file.exists():
            print("Character database not found.")
            return

        with open(data_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        self._official = [
            Character(
                id=item["id"],
                name=item["name"],
                category=item["category"],
            )
            for item in data.get("official", [])
        ]

        self._custom = [
            Character(
                id=item["id"],
                name=item["name"],
                category=item["category"],
            )
            for item in data.get("custom", [])
        ]

    def official_characters(self):
        return self._official

    def custom_characters(self):
        return self._custom