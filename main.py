import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from src.main_window import MainWindow

UI_PATH = Path(__file__).parent / "src" / "basic_example.ui"


def main() -> int:
    """Entry point for exemples_chapitre_4."""
    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    return app.exec()


if __name__ == "__main__":
    main()
