# my_styles.py — оформлення всієї гри (Qt Style Sheets, схоже на CSS)
# Порядок важливий: загальне правило QWidget — першим, конкретні віджети — після нього.

STYLESHEET = '''
QWidget {
    background-color: #EAF6FF;
    color: #2B2B3A;
    font-size: 15px;
}
QLabel#title {
    font-size: 26px;
    font-weight: bold;
    color: #2A4D8F;
}
QLabel#speech {
    background-color: #FFFFFF;
    border: 2px solid #8FB3D9;
    border-radius: 12px;
    padding: 8px 14px;
    font-size: 17px;
}
QPushButton {
    background-color: #FFD166;
    border: 2px solid #C99A2E;
    border-radius: 12px;
    padding: 10px 22px;
    font-weight: bold;
    font-size: 16px;
}
QPushButton:hover {
    background-color: #FFE29A;
}
QPushButton:pressed {
    background-color: #F4B942;
}
QPushButton:disabled {
    background-color: #E3E3E3;
    border-color: #C4C4C4;
    color: #8A8A8A;
}
QLineEdit {
    background-color: #FFFFFF;
    border: 2px solid #8FB3D9;
    border-radius: 8px;
    padding: 6px 10px;
}
QLineEdit:focus {
    border-color: #2A4D8F;
}
QProgressBar {
    background-color: #FFFFFF;
    border: 2px solid #8C8C9A;
    border-radius: 9px;
    text-align: center;
    min-height: 24px;
    font-weight: bold;
}
'''

# Колір заповнення шкали залежно від значення (див. game_win.py)
BAR_GREEN = 'QProgressBar::chunk { background-color: #6CCB7A; border-radius: 7px; }'
BAR_YELLOW = 'QProgressBar::chunk { background-color: #F6C445; border-radius: 7px; }'
BAR_RED = 'QProgressBar::chunk { background-color: #EF6A5B; border-radius: 7px; }'
