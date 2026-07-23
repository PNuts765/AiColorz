from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QLabel,
    QListWidget,
    QMainWindow,
    QSplitter,
    QStatusBar,
    QToolBar,
    QTreeWidget,
    QTreeWidgetItem,
)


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

        sidebar = QTreeWidget()
        sidebar.setHeaderHidden(True)

        official = QTreeWidgetItem(["Official Characters"])
        official.addChild(QTreeWidgetItem(["Rose"]))
        official.addChild(QTreeWidgetItem(["Lucy"]))
        official.addChild(QTreeWidgetItem(["Magnolia"]))

        my_chars = QTreeWidgetItem(["My Characters"])

        sidebar.addTopLevelItem(official)
        sidebar.addTopLevelItem(my_chars)
        sidebar.expandAll()

        preview = QLabel("Preview Area")
        preview.setAlignment(Qt.AlignmentFlag.AlignCenter)

        splitter.addWidget(sidebar)
        splitter.addWidget(preview)

        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 4)

        self.setCentralWidget(splitter)

    def create_statusbar(self):
        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)