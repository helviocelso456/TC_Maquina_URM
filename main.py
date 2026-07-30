import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from ui.main_window import MainWindow

# Ponto de entrada da aplicacao Simulador URM
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Estilo Qt Fusion para aspeto consistente entre plataformas
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
