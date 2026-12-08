from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

import instr

class Mainwin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        self.show()
        
    def set_appear(self):
        self.setWindowTitle(instr.txt_title)
        self.resize(instr.win_width, instr.win_height)
        self.move(instr.win_x, instr.win_y)

    def initUI(self):
        self.hello_text = QLabel(instr.txt_hello)
        self.instruction = QLabel(instr.txt_instruction)
        self.btn_next = QPushButton(instr.txt_next)

        self.hello_text.setStyleSheet("""
                        font-size:  32px;
                        font-family: Georgia;
                        color:#1A1A1A;
                        """)
        self.instruction.setWordWrap(True)
        self.hello_text.setWordWrap(True)

        self.layout_line = QVBoxLayout()

        self.layout_line.addWidget(self.hello_text, alignment = Qt.AlignLeft)
        self.layout_line.addWidget(self.instruction, alignment = Qt.AlignLeft)
        self.layout_line.addWidget(self.btn_next, alignment = Qt.AlignCenter)

        self.setLayout(self.layout_line)
        
        
app = QApplication([])
mw = Mainwin()
app.exec()