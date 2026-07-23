from PySide6.QtCore import Signal
from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem

from app.services.character_service import CharacterService


class CharacterSidebar(QTreeWidget):
    character_selected = Signal(object)

    def __init__(self):
        super().__init__()

        self.setHeaderHidden(True)

        self.service = CharacterService()
        self.item_to_character = {}

        self.build_tree()

        self.itemClicked.connect(self.on_item_clicked)

    def build_tree(self):
        self.clear()
        self.item_to_character.clear()

        official = QTreeWidgetItem(["Official Characters"])

        for character in self.service.official_characters():
            item = QTreeWidgetItem([character.name])
            official.addChild(item)
            self.item_to_character[item] = character

        custom = QTreeWidgetItem(["My Characters"])

        for character in self.service.custom_characters():
            item = QTreeWidgetItem([character.name])
            custom.addChild(item)
            self.item_to_character[item] = character

        self.addTopLevelItem(official)
        self.addTopLevelItem(custom)

        self.expandAll()

    def on_item_clicked(self, item, column):
        character = self.item_to_character.get(item)

        if character:
            self.character_selected.emit(character)