from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QLabel

app = QApplication()

font = QFont()
font.setPixelSize(100)

label = QLabel('Deixa um like!') # primeiro o texto
label.setFont(font) # depois a configuração de fonte
label.show() # depois mostra

app.exec()
