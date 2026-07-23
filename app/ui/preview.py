from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class PreviewPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.title = QLabel("No Character Selected")
        self.title.setAlignment(Qt.AlignCenter)

        self.details = QLabel("Select a character from the sidebar.")
        self.details.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(self.title)
        layout.addWidget(self.details)
        layout.addStretch()

        self.setLayout(layout)

    def show_character(self, character):
        self.title.setText(character.name)

        self.details.setText(
            f"ID: {character.id}\n"
            f"Category: {character.category}"
        )