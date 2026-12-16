from PyQt6.QtWidgets import QLabel
from PyQt6.QtWidgets import QHBoxLayout
from PyQt6.QtWidgets import QVBoxLayout
from PyQt6.QtWidgets import QWidget

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        self.run()

    def run(self):
        self.setup_window()
        self.setup_ui()

    def setup_window(self):
        self.setWindowTitle("KMS - Kluster Maintenance System")
        self.setGeometry(0, 0, 1100, 900)
        self.setMinimumSize(1100, 900)

    def setup_ui(self):
        layout = QVBoxLayout(self) # entire tab

        header_layout = QHBoxLayout() # header
        label = QLabel(self)
        header_layout.addStretch() # left align

        footer_layout = QHBoxLayout() # footer
        # singleton status bar goes here