from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem

from app.services.character_service import CharacterService


class CharacterSidebar(QTreeWidget):
    def __init__(self):
        super().__init__()

        self.setHeaderHidden(True)

        self.service = CharacterService()

        self.build_tree()

    def build_tree(self):
        self.clear()

        official = QTreeWidgetItem(["Official Characters"])

        for character in self.service.official_characters():
            official.addChild(QTreeWidgetItem([character.name]))

        custom = QTreeWidgetItem(["My Characters"])

        for character in self.service.custom_characters():
            custom.addChild(QTreeWidgetItem([character.name]))

        self.addTopLevelItem(official)
        self.addTopLevelItem(custom)

        self.expandAll()