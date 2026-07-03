from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication, QLabel, QPushButton

app = QApplication()

fontLabel = QFont()
fontLabel.setPixelSize(90)
fontButton = QFont()
fontButton.setPixelSize(20)
fontButton.setBold(True)
fontButton.setItalic(True)

label = QLabel('Deixa um like!')
label.setFont(fontLabel)
label.setAlignment(Qt.AlignCenter)

botao = QPushButton('Botão!')
botao.setFont(fontButton)
botao.show()

label.show()

app.exec()
