from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QSplitter, QStatusBar, QToolBar

from app.ui.preview import PreviewPanel
from app.ui.sidebar import CharacterSidebar


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("AiColorz")
        self.resize(1400, 900)

        self.create_menu()
        self.create_toolbar()
        self.create_layout()
        self.create_statusbar()

    def create_menu(self):
        menu = self.menuBar()

        menu.addMenu("File")
        menu.addMenu("Edit")
        menu.addMenu("View")
        menu.addMenu("Tools")
        menu.addMenu("Help")

    def create_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

    def create_layout(self):
        splitter = QSplitter(Qt.Horizontal)

        self.sidebar = CharacterSidebar()
        self.preview = PreviewPanel()

        self.sidebar.character_selected.connect(
            self.preview.show_character
        )

        splitter.addWidget(self.sidebar)
        splitter.addWidget(self.preview)

        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 4)

        self.setCentralWidget(splitter)

    def create_statusbar(self):
        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)