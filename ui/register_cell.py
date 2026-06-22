from PyQt5.QtWidgets import QFrame, QVBoxLayout, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from config import C


class RegisterCell(QFrame):

    def __init__(self, index: int, parent=None):
        super().__init__(parent)
        self.index = index
        self.setFixedSize(70, 58)

        vl = QVBoxLayout(self)
        vl.setContentsMargins(4, 5, 4, 5)
        vl.setSpacing(1)

        self.lbl_name = QLabel(f"R{index}")
        self.lbl_name.setAlignment(Qt.AlignCenter)
        self.lbl_name.setFont(QFont("Segoe UI", 9, QFont.Bold))

        self.lbl_val = QLabel("0")
        self.lbl_val.setAlignment(Qt.AlignCenter)
        self.lbl_val.setFont(QFont("Consolas", 18, QFont.Bold))

        vl.addWidget(self.lbl_name)
        vl.addWidget(self.lbl_val)

        self._apply("idle")

    def set_value(self, value: int, state: str = "idle"):
        self.lbl_val.setText(str(value))
        self._apply(state)

    def _apply(self, state: str):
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
        self.lbl_val.setStyleSheet(
            f"color: {C['white']}; background: transparent; border: none;"
        )
