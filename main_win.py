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
        self.initUI()
        self.show()

    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        self.text_hello = QLabel(txt_hello)
        self.text_hello.setObjectName('title')

        self.egg = QLabel()
        egg_pixmap = QPixmap(os.path.join(IMAGES_DIR, 'egg.png'))
        self.egg.setPixmap(egg_pixmap.scaled(170, 170, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        self.text_rules = QLabel(txt_rules)
        self.text_rules.setWordWrap(True)

        self.text_name = QLabel(txt_name)
        self.line_name = QLineEdit()
        self.line_name.setPlaceholderText(txt_hintname)
        self.line_name.setMaxLength(15)

        self.text_color = QLabel(txt_color)
        self.color_buttons = []
        for code, title in COLORS:
            btn = QRadioButton(title)
            btn.color_code = code                       
            self.color_buttons.append(btn)
        self.color_buttons[0].setChecked(True)          

        self.btn_start = QPushButton(txt_start)

        self.name_line = QHBoxLayout()
        self.name_line.addWidget(self.text_name)
        self.name_line.addWidget(self.line_name)

        self.color_line = QHBoxLayout()
        self.color_line.addWidget(self.text_color)
        for btn in self.color_buttons:
            self.color_line.addWidget(btn)

        self.main_line = QVBoxLayout()
        self.main_line.addWidget(self.text_hello, alignment=Qt.AlignCenter)
        self.main_line.addWidget(self.egg, alignment=Qt.AlignCenter)
        self.main_line.addWidget(self.text_rules)
        self.main_line.addLayout(self.name_line)
        self.main_line.addLayout(self.color_line)
        self.main_line.addWidget(self.btn_start, alignment=Qt.AlignCenter)
        self.setLayout(self.main_line)



QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

app = QApplication([])
app.setStyleSheet(STYLESHEET)
mw = MainWin()
app.exec()