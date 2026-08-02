from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel, QLineEdit
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from config import C


# Celula visual para um registo individual na interface
class RegisterCell(QFrame):

    def __init__(self, index: int, parent=None):
        # Cria celula visual com label e campo editavel para o registo
        super().__init__(parent)
        self.index = index
        self.setFixedSize(70, 62)

        vl = QVBoxLayout(self)
        vl.setContentsMargins(4, 3, 4, 3)
        vl.setSpacing(0)

        # Nome do registo (ex: R1, R2, ...)
        self.lbl_name = QLabel(f"R{index}")
        self.lbl_name.setAlignment(Qt.AlignCenter)
        self.lbl_name.setFont(QFont("Segoe UI", 9, QFont.Bold))

        # Entrada numerica editavel para o valor do registo
        self.val_input = QLineEdit("0")
        self.val_input.setAlignment(Qt.AlignCenter)
        self.val_input.setFont(QFont("Consolas", 18, QFont.Bold))
        self.val_input.setReadOnly(False)

        vl.addWidget(self.lbl_name)
        vl.addWidget(self.val_input)

        # Aplica o estilo inicial (estado idle)
        self._apply("idle")

    def get_value(self) -> int:
        # Le o valor actual do registo como inteiro
        try:
            return int(self.val_input.text())
        except ValueError:
            return 0

    def set_value(self, value: int, state: str = "idle"):
        # Define o valor e o estado visual do registo
        self.val_input.setText(str(value))
        self._apply(state)

    def _apply(self, state: str):
        # Aplica o estilo consoante o estado: idle, changed (alterado) ou active (activo)
        states = {
            "idle":    (C["surface2"],       C["border"],   C["text_dim"]),
            "changed": (C["warning"] + "22", C["warning"],  C["warning"]),
            "active":  (C["blue"]    + "22", C["blue"],     C["blue"]),
        }
        bg, border, name_clr = states.get(state, states["idle"])
        self.setStyleSheet(
            f"QFrame {{"
            f"  background: {bg};"
            f"  border: 1.5px solid {border};"
            f"  border-radius: 8px;"
            f"}}"
        )
        self.lbl_name.setStyleSheet(
            f"color: {name_clr}; letter-spacing: 1px;"
            f"background: transparent; border: none;"
        )
        self.val_input.setStyleSheet(
            f"color: {C['white']}; background: transparent; border: none;"
            f"font-size: 18px; font-weight: bold;"
        )
