import sys
import urllib.request
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLineEdit, QPushButton, QLabel)
from PySide6.QtGui import QPixmap, QFont
from PySide6.QtCore import Qt

# URL da imagem que você pode personalizar
URL_IMAGEM_POKEMON = "https://assets.pokemon.com/assets/cms2/img/pokedex/full/025.png"

class PokemonWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("main.py")
        self.setFixedSize(500, 450)
        
        # Estilo geral da janela (Dark Mode baseado na imagem image_4a1542.png)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #2d2d2d;
            }
            QWidget {
                background-color: #2d2d2d;
                color: #ffffff;
            }
        """)
        
        # Widget Central e Layout Principal
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QVBoxLayout(widget_central)
        layout_principal.setContentsMargins(30, 20, 30, 20)
        layout_principal.setSpacing(15)
        
        # --- Linha Superior (Input e Botão Get!) ---
        layout_superior = QHBoxLayout()
        layout_superior.setSpacing(15)
        
        # Campo de Texto (Input)
        self.input_id = QLineEdit()
        self.input_id.setPlaceholderText("Pokemon id!")
        self.input_id.setFont(QFont("Arial", 14))
        self.input_id.setStyleSheet("""
            QLineEdit {
                background-color: transparent;
                border: none;
                border-bottom: 2px solid #ff6699; /* Linha rosa característica */
                color: #888888;
                padding-bottom: 5px;
            }
            QLineEdit:focus {
                color: #ffffff;
            }
        """)
        
        # Botão Get!
        self.btn_get = QPushButton("Get!")
        self.btn_get.setFont(QFont("Arial", 14))
        self.btn_get.setCursor(Qt.PointingHandCursor)
        self.btn_get.setStyleSheet("""
            QPushButton {
                background-color: #404040;
                border: 1px solid #555555;
                border-radius: 4px;
                color: #ffffff;
                padding: 8px 25px;
            }
            QPushButton:hover {
                background-color: #4f4f4f;
            }
            QPushButton:pressed {
                background-color: #333333;
            }
        """)
        
        layout_superior.addWidget(self.input_id, stretch=3)
        layout_superior.addWidget(self.btn_get, stretch=1)
        layout_principal.addLayout(layout_superior)
        
        # --- Nome do Pokémon ---
        self.label_nome = QLabel("Pikachu")
        self.label_nome.setFont(QFont("Arial", 18))
        self.label_nome.setAlignment(Qt.AlignCenter)
        self.label_nome.setStyleSheet("color: #ffffff; margin-top: 10px;")
        layout_principal.addWidget(self.label_nome)
        
        # --- Imagem do Pokémon ---
        self.label_imagem = QLabel()
        self.label_imagem.setAlignment(Qt.AlignCenter)
        self.carregar_imagem_url(URL_IMAGEM_POKEMON)
        layout_principal.addWidget(self.label_imagem)
        
    def carregar_imagem_url(self, url):
        """Carrega a imagem diretamente da URL configurada"""
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            dados_imagem = urllib.request.urlopen(req).read()
            pixmap = QPixmap()
            pixmap.loadFromData(dados_imagem)
            
            # Redimensiona mantendo a proporção para caber na tela
            self.label_imagem.setPixmap(pixmap.scaled(220, 220, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        except Exception as e:
            self.label_imagem.setText("[Erro ao carregar imagem]")
            print(f"Erro: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = PokemonWindow()
    janela.show()
    sys.exit(app.exec())