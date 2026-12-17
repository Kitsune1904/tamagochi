import os
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (QWidget, QLabel, QPushButton, QProgressBar,
                             QVBoxLayout, QHBoxLayout)

from instr import *
from my_styles import BAR_GREEN, BAR_YELLOW, BAR_RED
# from final_win import FinalWin

class GameWin(QWidget):
    def __init__(self, pet, start_win):
        super().__init__()
        self.pet = pet
        self.start_win = start_win
        self.timer = QTimer()
        self.initUI()
        self.set_appear()
        self.show()
    
    def set_appear(self):
        self.setWindowTitle(txt_title + ': ' + self.pet.name)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)

    def initUI(self):
        self.text_info = QLabel()
        self.text_info.setObjectName('title')

        self.picture = QLabel()
        self.picture.setAlignment(Qt.AlignCenter)
        self.picture.setMinimumSize(240, 240)
        self.text_say = QLabel()
        self.text_say.setObjectName('speech')
        self.text_say.setAlignment(Qt.AlignCenter)

        self.text_food = QLabel(txt_food)
        self.bar_food = self.make_bar()
        self.text_fun = QLabel(txt_fun)
        self.bar_fun = self.make_bar()
        self.text_energy = QLabel(txt_energy)
        self.bar_energy = self.make_bar()

        self.btn_feed = QPushButton(txt_feed)
        self.btn_play = QPushButton(txt_play)
        self.btn_sleep = QPushButton(txt_sleep)

        # --- лейаути ---
        self.l_line = QVBoxLayout()
        self.l_line.addWidget(self.picture, alignment=Qt.AlignCenter)
        self.l_line.addWidget(self.text_say, alignment=Qt.AlignCenter)

        self.r_line = QVBoxLayout()
        self.r_line.addStretch(1)
        for label, bar in ((self.text_food, self.bar_food),
                           (self.text_fun, self.bar_fun),
                           (self.text_energy, self.bar_energy)):
            self.r_line.addWidget(label)
            self.r_line.addWidget(bar)
        self.r_line.addStretch(1)

        self.center_line = QHBoxLayout()
        self.center_line.addLayout(self.l_line, stretch=3)
        self.center_line.addLayout(self.r_line, stretch=2)

        self.buttons_line = QHBoxLayout()
        self.buttons_line.addWidget(self.btn_feed)
        self.buttons_line.addWidget(self.btn_play)
        self.buttons_line.addWidget(self.btn_sleep)

        self.main_line = QVBoxLayout()
        self.main_line.addWidget(self.text_info, alignment=Qt.AlignCenter)
        self.main_line.addLayout(self.center_line)
        self.main_line.addLayout(self.buttons_line)
        self.setLayout(self.main_line)

    def make_bar(self):
        bar = QProgressBar()
        bar.setRange(0, MAX_VALUE)
        bar.setFormat('%v')
        bar.setMinimumWidth(260)
        return bar