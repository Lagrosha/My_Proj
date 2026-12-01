from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

import instr

class Mainwin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.show()
        
    def set_appear(self):
        self.setWindowTitle(instr.txt_title)
        self.resize(instr.win_width, instr.win_height)
        self.move(instr.win_x, instr.win_y)

app = QApplication([])
mw = Mainwin()
app.exec()