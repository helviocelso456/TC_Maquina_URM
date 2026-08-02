# Paleta de cores do tema escuro usada em toda a interface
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

# Cores associadas a cada instrucao URM para realce no editor
INSTR_COLOR = {
    "Z": C["red"],
    "S": C["green"],
    "T": C["blue"],
    "J": C["orange"],
}

# Folha de estilo global QT para o tema escuro da interface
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

# Exemplos de algoritmos URM pre-definidos com codigo e descricao
EXAMPLES = {
    "f(x,y) = x + y  —  Soma": {
        "code": """// f(x,y) = x + y (R2 + R3)
T(2,1)
Z(4)
J(4,3,7)
S(1)
S(4)
J(4,4,3)""",
        "desc": "Soma dois numeros: R1 = R2 + R3. Entrada: R2=x, R3=y. Saida: R1=x+y."
    },
    "f(x,y) = x * y  —  Multiplicação": {
        "code": """// f(x,y) = x * y (R2 * R3)
Z(1)
Z(4)
J(4,3,11)
Z(5)
J(5,2,9)
S(1)
S(5)
J(5,5,5)
S(4)
J(4,4,3)""",
        "desc": "Multiplica dois numeros: R1 = R2 * R3. Entrada: R2=x, R3=y. Saida: R1=x*y."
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
        "desc": "Calcula o factorial de x. Entrada: R1=x. Saida: R1=x!. Para x=0 ou x=1, resultado=1."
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
    "f(x,y) = x ^ y  —  Potenciação": {
        "code": """// f(x,y) = x ^ y (R2 ^ R3) — Multiplicação repetida
S(1)
Z(4)
J(4,3,10)
Z(5)
J(5,2,9)
S(1)
S(5)
J(5,5,5)
S(4)
J(4,4,2)""",
        "desc": "Potenciacao: R1 = R2 ^ R3. Entrada: R2=base, R3=expoente. Saida: R1=resultado."
    },
    "f(x,y) = x / y  —  Divisao Inteira": {
        "code": """// f(x,y) = x / y (divisao inteira)
Z(3)
T(1,5)
Z(6)
Z(7)
Z(8)
J(8,2,10)
S(7)
S(8)
J(8,8,6)
J(6,5,18)
J(7,5,15)
S(6)
S(7)
J(6,6,10)
T(6,5)
S(3)
J(5,5,3)
T(3,1)""",
        "desc": "Divisao inteira de x por y. Entrada: R1=x, R2=y. Saida: R1=x/y (parte inteira). Assume y > 0."
    },
    "mdc(x,y)  —  Maximo Divisor Comum": {
        "code": """// mdc(x,y) — Algoritmo de Euclides
J(1,2,12)
J(1,2,5)
Z(3)
T(2,4)
T(1,2)
T(4,1)
J(1,1,1)
Z(3)
T(1,4)
T(2,1)
T(4,2)
J(1,1,1)
T(1,3)""",
        "desc": "Maximo Divisor Comum de x e y (Algoritmo de Euclides). Entrada: R1=x, R2=y. Saida: R1=mdc(x,y)."
    },
    "fib(x)  —  Fibonacci": {
        "code": """// fib(x) — numero de Fibonacci
Z(3)
Z(4)
S(4)
Z(5)
J(5,1,12)
Z(6)
Z(7)
S(7)
J(7,3,10)
S(6)
S(7)
J(1,1,7)
T(4,3)
T(6,4)
S(5)
J(1,1,5)
T(3,1)""",
        "desc": "Calcula o x-esimo numero de Fibonacci. Entrada: R1=x. Saida: R1=fib(x). fib(0)=0, fib(1)=1, fib(2)=1, fib(3)=2, ..."
    },
    "igual(x,y)  —  Igualdade": {
        "code": """// igual(x,y) — verifica se x == y
Z(3)
J(1,2,5)
J(3,3,7)
S(3)
J(1,1,1)""",
        "desc": "Verifica se x e igual a y. Entrada: R1=x, R2=y. Saida: R1=1 se x=y, R1=0 caso contrario."
    },
    "menor(x,y)  —  Menor Que": {
        "code": """// menor(x,y) — verifica se x < y
Z(3)
T(2,4)
Z(5)
J(4,5,9)
S(3)
S(5)
J(1,1,5)
Z(3)
S(3)
J(3,4,11)
Z(3)
J(1,1,1)""",
        "desc": "Verifica se x e menor que y. Entrada: R1=x, R2=y. Saida: R1=1 se x<y, R1=0 caso contrario."
    },
    "primo(x)  —  Primalidade": {
        "code": """// primo(x) — verifica se x e primo
Z(3)
J(1,3,18)
J(1,3,18)
Z(4)
S(4)
Z(5)
S(5)
J(5,1,16)
Z(6)
Z(7)
J(7,4,14)
Z(8)
J(8,5,12)
S(6)
S(8)
J(1,1,8)
J(6,1,16)
S(7)
J(1,1,7)
S(5)
J(1,1,6)
S(3)
J(1,1,1)""",
        "desc": "Verifica se x e primo. Entrada: R1=x. Saida: R1=1 se primo, R1=0 caso contrario. Para x < 2, resultado=0."
    },
    "soma3(x,y,z) = x+y+z  —  Soma de Tres": {
        "code": """// soma3(x,y,z) = x + y + z
Z(4)
J(4,2,6)
S(1)
S(4)
J(1,1,2)
Z(4)
J(4,3,11)
S(1)
S(4)
J(1,1,7)""",
        "desc": "Soma tres numeros. Entrada: R1=x, R2=y, R3=z. Saida: R1=x+y+z."
    },
    "raiz_quadrada(x)  —  Raiz Quadrada": {
        "code": """// raiz_quadrada(x) = floor(sqrt(x))
Z(3)
Z(4)
S(5)
T(4,6)
Z(7)
J(7,5,10)
S(6)
S(7)
J(1,1,6)
Z(7)
J(7,6,15)
J(7,1,20)
S(7)
J(1,1,11)
T(6,4)
S(3)
S(5)
S(5)
J(1,1,4)
T(3,1)""",
        "desc": "Raiz quadrada inteira (parte inteira). Entrada: R1=x. Saida: R1=floor(sqrt(x))."
    },
    "par_impar(x)  —  Par ou Impar": {
        "code": """// par_impar(x) -- 0 se par, 1 se impar
Z(4)
J(4,1,8)
S(5)
J(5,1,10)
S(4)
S(4)
J(1,1,2)
Z(1)
J(1,1,12)
Z(1)
S(1)""",
        "desc": "Verifica se x e par ou impar. Entrada: R1=x. Saida: R1=0 se par, R1=1 se impar."
    },
    "quadrado(x) = x²  —  Quadrado": {
        "code": """// quadrado(x) = x * x
Z(3)
Z(4)
J(3,1,12)
T(1,5)
Z(6)
J(5,6,10)
S(4)
S(6)
J(1,1,6)
S(3)
J(1,1,3)
T(4,1)""",
        "desc": "Eleva x ao quadrado. Entrada: R1=x. Saida: R1=x^2."
    },
    "media(x,y) = floor((x+y)/2)  —  Media": {
        "code": """// media(x,y) = floor((x+y)/2)
Z(3)
J(3,2,6)
S(1)
S(3)
J(1,1,2)
Z(2)
S(2)
S(2)
Z(3)
Z(5)
J(5,2,15)
J(5,1,27)
S(5)
J(1,1,11)
Z(5)
T(2,6)
J(6,1,22)
J(5,1,25)
S(5)
S(6)
J(1,1,17)
T(5,1)
S(3)
J(1,1,10)
Z(1)
J(1,1,23)
T(3,1)""",
        "desc": "Media inteira de x e y. Entrada: R1=x, R2=y. Saida: R1=floor((x+y)/2)."
    },
    "seno(x)  —  Seno (lookup *100)": {
        "code": """
T(1,2)
Z(3)
J(2,3,100)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,102)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,154)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,227)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,316)
Z(1)
J(1,1,418)
Z(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
""",
        "desc": "Seno de x graus (0,30,45,60,90). Entrada: R1=x. Saida: R1=sin(x)*100. Ex: R1=30 -> R1=50."
    },
    "cosseno(x)  —  Cosseno (lookup *100)": {
        "code": """
T(1,2)
Z(3)
J(2,3,100)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,202)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,291)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,364)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
S(3)
J(2,3,416)
Z(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
S(1)
J(1,1,418)
Z(1)
J(1,1,418)
""",
        "desc": "Cosseno de x graus (0,30,45,60,90). Entrada: R1=x. Saida: R1=cos(x)*100. Ex: R1=60 -> R1=50."
    },
    "[ Programa personalizado ]": {
        "code": "",
        "desc": "Escreva o seu proprio programa URM no editor."
    },
}
