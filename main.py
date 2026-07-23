import sys

from PySide6.QtWidgets import QApplication

from app.ui.application import AiColorzApplication


def main():
    app = QApplication(sys.argv)

    window = AiColorzApplication()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()