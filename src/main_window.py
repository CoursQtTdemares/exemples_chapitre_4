from PyQt6.QtWidgets import QMainWindow

from src.ui_mainwindow import Ui_MainWindow


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.submit_button.clicked.connect(self.handle_submit)

    def handle_submit(self) -> None:
        name = self.name_line_edit.text()
        self.result_label.setText(f"Hello {name}!")
