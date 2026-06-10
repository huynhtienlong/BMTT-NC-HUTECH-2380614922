import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPlainTextEdit, QLineEdit, QVBoxLayout, QWidget, QLabel

class TestWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("KIỂM TRA NHẬP LIỆU")
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        layout.addWidget(QLabel("Plain Text (có thể gõ):"))
        self.plain = QPlainTextEdit()
        layout.addWidget(self.plain)

        layout.addWidget(QLabel("Key (có thể gõ):"))
        self.key = QLineEdit()
        layout.addWidget(self.key)

        layout.addWidget(QLabel("Cipher Text (có thể gõ):"))
        self.cipher = QPlainTextEdit()
        layout.addWidget(self.cipher)

        self.plain.setPlainText("Hãy thử gõ vào đây...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = TestWindow()
    w.show()
    sys.exit(app.exec_())
