C = {
    "bg":           "#0D1320",
    "surface":      "#17202c",
    "surface2":     "#11161f",
    "surface3":     "#1A1F29",
    "border":       "#202835",

    "red":          "#f75959",
    "green":        "#3ff180",
    "blue":         "#3f90f3",
    "orange":       "#f7882d",

    "success":      "#4ade80",
    "error":        "#f87171",
    "warning":      "#fbbf24",
    "info":         "#60a5fa",
    "purple":       "#a78bfa",

    "text":         "#e5e7eb",
    "text_dim":     "#9ca3af",
    "text_muted":   "#6b7280",
    "white":        "#f9fafb",
}

INSTR_COLOR = {
    "Z": C["red"],
    "S": C["green"],
    "T": C["blue"],
    "J": C["orange"],
}

DARK_STYLESHEET = f"""
* {{
    outline: none;
}}

QMainWindow, QWidget {{
    background-color: {C["bg"]};
    color: {C["text"]};
    font-family: 'Segoe UI', 'Arial', sans-serif;
    font-size: 13px;
}}

QSplitter::handle {{
    background-color: {C["border"]};
}}

QGroupBox {{
    border: 1px solid {C["border"]};
    border-radius: 8px;
    margin-top: 10px;
    padding-top: 10px;
    color: {C["text_dim"]};
    font-weight: bold;
    font-size: 10px;
    letter-spacing: 1px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
    background: {C["bg"]};
}}

QPlainTextEdit {{
    background-color: {C["surface"]};
    color: {C["white"]};
    border: 1px solid {C["border"]};
    border-radius: 6px;
    padding: 10px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 13px;
    selection-background-color: {C["blue"]}55;
}}

QTextEdit {{
    background-color: {C["surface"]};
    color: {C["text"]};
    border: 1px solid {C["border"]};
    border-radius: 6px;
    padding: 8px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 12px;
    selection-background-color: {C["blue"]}55;
}}

QPushButton {{
    background-color: {C["surface2"]};
    color: {C["text"]};
    border: 1px solid {C["border"]};
    border-radius: 6px;
    padding: 8px 16px;
    font-size: 12px;
    font-weight: bold;
    min-height: 32px;
}}
QPushButton:hover {{
    background-color: {C["surface3"]};
    border-color: {C["blue"]};
    color: {C["white"]};
}}
QPushButton:pressed {{
    background-color: {C["blue"]}33;
}}
QPushButton:disabled {{
    background-color: {C["surface"]};
    color: {C["text_muted"]};
    border-color: {C["surface3"]};
}}

QPushButton#btn_run {{
    background-color: {C["green"]};
    color: #052e16;
    border: none;
    font-size: 13px;
    font-weight: bold;
}}
QPushButton#btn_run:hover {{
    background-color: #22c55e;
    color: #000;
}}
QPushButton#btn_run:disabled {{
    background-color: {C["surface3"]};
    color: {C["text_muted"]};
}}

QPushButton#btn_step {{
    background-color: {C["warning"]};
    color: #664d00;
    border: none;
    font-weight: bold;
}}
QPushButton#btn_step:hover {{
    background-color: #fcd34d;
    color: #000;
}}
QPushButton#btn_step:disabled {{
    background-color: {C["surface3"]};
    color: {C["text_muted"]};
}}

QPushButton#btn_stop {{
    background-color: {C["red"]};
    color: #450a0a;
    border: none;
    font-weight: bold;
}}
QPushButton#btn_stop:hover {{
    background-color: #ef4444;
    color: #fff;
}}
QPushButton#btn_stop:disabled {{
    background-color: {C["surface3"]};
    color: {C["text_muted"]};
}}

QPushButton#btn_reset {{
    background-color: {C["surface2"]};
    color: {C["text_dim"]};
    border: 1px solid {C["border"]};
}}
QPushButton#btn_reset:hover {{
    color: {C["warning"]};
    border-color: {C["warning"]};
    background-color: {C["surface3"]};
}}

QPushButton#btn_clear_log {{
    background: none;
    border: 1px solid {C["border"]};
    color: {C["text_muted"]};
    font-size: 11px;
    padding: 3px 8px;
    min-height: 0;
    border-radius: 4px;
}}
QPushButton#btn_clear_log:hover {{
    border-color: {C["error"]};
    color: {C["error"]};
}}

QSpinBox {{
    background-color: {C["surface2"]};
    color: {C["white"]};
    border: 1px solid {C["border"]};
    border-radius: 5px;
    padding: 4px 8px;
    font-family: 'Consolas', monospace;
    font-size: 13px;
    min-height: 28px;
}}
QSpinBox:focus {{
    border-color: {C["blue"]};
}}
QSpinBox::up-button, QSpinBox::down-button {{
    background-color: {C["surface3"]};
    border: none;
    width: 18px;
}}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
    background-color: {C["border"]};
}}

QTabWidget::pane {{
    border: 1px solid {C["border"]};
    border-radius: 0 6px 6px 6px;
    background: {C["surface"]};
}}
QTabBar::tab {{
    background: {C["surface2"]};
    color: {C["text_dim"]};
    border: 1px solid {C["border"]};
    border-bottom: none;
    padding: 8px 16px;
    margin-right: 2px;
    border-radius: 6px 6px 0 0;
    font-size: 12px;
    font-weight: bold;
}}
QTabBar::tab:selected {{
    background: {C["surface"]};
    color: {C["white"]};
    border-top: 2px solid {C["blue"]};
}}
QTabBar::tab:hover:!selected {{
    color: {C["text"]};
    background: {C["surface3"]};
}}

QTableWidget {{
    background-color: {C["surface"]};
    color: {C["text"]};
    border: none;
    gridline-color: {C["surface2"]};
    font-family: 'Consolas', monospace;
    font-size: 13px;
}}
QTableWidget::item {{
    padding: 6px 10px;
    border: none;
}}
QTableWidget::item:selected {{
    background-color: {C["blue"]}33;
    color: {C["white"]};
}}
QHeaderView::section {{
    background-color: {C["surface2"]};
    color: {C["text_dim"]};
    border: none;
    border-bottom: 2px solid {C["border"]};
    padding: 8px 10px;
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 1px;
}}

QComboBox {{
    background-color: {C["surface2"]};
    color: {C["text"]};
    border: 1px solid {C["border"]};
    border-radius: 6px;
    padding: 6px 10px;
    min-height: 30px;
}}
QComboBox:focus {{
    border-color: {C["blue"]};
}}
QComboBox::drop-down {{
    border: none;
    width: 24px;
}}
QComboBox QAbstractItemView {{
    background-color: {C["surface2"]};
    color: {C["text"]};
    border: 1px solid {C["border"]};
    selection-background-color: {C["blue"]}44;
    outline: none;
}}

QScrollBar:vertical {{
    background: {C["surface"]};
    width: 7px;
    border-radius: 4px;
}}
QScrollBar::handle:vertical {{
    background: {C["border"]};
    border-radius: 4px;
    min-height: 24px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
QScrollBar:horizontal {{
    background: {C["surface"]};
    height: 7px;
    border-radius: 4px;
}}
QScrollBar::handle:horizontal {{
    background: {C["border"]};
    border-radius: 4px;
}}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ width: 0; }}

QStatusBar {{
    background-color: {C["surface"]};
    color: {C["text_muted"]};
    border-top: 1px solid {C["border"]};
    font-size: 11px;
    font-family: 'Consolas', monospace;
    padding: 2px 8px;
}}

QToolTip {{
    background-color: {C["surface3"]};
    color: {C["white"]};
    border: 1px solid {C["border"]};
    border-radius: 4px;
    padding: 6px 10px;
    font-size: 12px;
}}
"""

EXAMPLES = {
    "f(x,y) = x + y  —  Soma": {
        "code": """// f(x,y) = x + y
J(3,2,5)
S(1)
S(3)
J(1,1,1)""",
        "desc": "Soma dois numeros: adiciona 1 a R1 exactamente R2 vezes. Entrada: R1=x, R2=y. Saida: R1=x+y."
    },
    "f(x,y) = x * y  —  Multiplicação": {
        "code": """// f(x,y) = x * y
J(3,2,10)
T(1,5)
Z(6)
J(5,6,8)
S(4)
S(6)
J(1,1,4)
S(3)
J(1,1,1)
T(4,1)""",
        "desc": "Multiplica x por y: adiciona x a si proprio y vezes usando loops aninhados. Entrada: R1=x, R2=y. Saida: R1=x*y."
    },
    "f(x) = x!  —  Factorial": {
        "code": """// f(x) = x!
Z(3)
S(3)
Z(2)
J(2,1,18)
S(2)
T(3,4)
Z(3)
Z(5)
J(5,2,17)
Z(6)
J(6,4,15)
S(3)
S(6)
J(1,1,11)
S(5)
J(1,1,9)
J(1,1,4)
T(3,1)""",
        "desc": "Calcula o factorial de x. Entrada: R1=x. Saida: R1=x!. Usa R3-R6 como temporarios."
    },
    "monus(x,y)  —  Subtracção truncada": {
        "code": """// monus(x,y) = max(x-y, 0)
Z(3)
T(2,4)
J(4,1,8)
J(3,1,10)
S(3)
S(4)
J(1,1,3)
T(3,1)
J(1,1,11)
Z(1)""",
        "desc": "Subtaccao truncada: devolve x-y se x>=y, 0 caso contrario. Entrada: R1=x, R2=y. Saida: R1=max(x-y,0)."
    },
    "max(x,y)  —  Máximo": {
        "code": """// max(x,y)
T(1,4)
T(2,5)
J(4,2,8)
J(5,1,10)
S(4)
S(5)
J(1,1,3)
T(2,1)
J(1,1,10)""",
        "desc": "Devolve o maior entre x e y. Entrada: R1=x, R2=y. Saida: R1=max(x,y)."
    },
    "f(x) = x + 1  —  Sucessor": {
        "code": "S(1)",
        "desc": "Incrementa x em 1. Entrada: R1=x. Saida: R1=x+1."
    },
    "[ Programa personalizado ]": {
        "code": "",
        "desc": "Escreva o seu proprio programa URM no editor."
    },
}
