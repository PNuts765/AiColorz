from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel


class PreviewPanel(QLabel):
    def __init__(self):
        super().__init__("Preview Area")

        self.setAlignment(Qt.AlignmentFlag.AlignCenter)