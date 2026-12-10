import os
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QLineEdit,
                             QRadioButton, QVBoxLayout, QHBoxLayout, QMessageBox)

from instr import *
from my_styles import STYLESHEET
from pet import Pet


class MainWin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.show()

    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)


QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

app = QApplication([])
app.setStyleSheet(STYLESHEET)
mw = MainWin()
app.exec()