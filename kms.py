import sys

from PyQt6.QtWidgets import QApplication
from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtWidgets import QDialog

from ui.core.main_window import MainWindow

def main() -> None:
    app = QApplication(sys.argv)
    while True:
        window = MainWindow()
        window.show()
        app.exec()
    

if __name__ == "__main__":
    main()