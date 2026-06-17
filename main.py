 
import sys
import re
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QFrame,
    QVBoxLayout, QLabel, QPlainTextEdit,
    QTextEdit, QTableWidgetItem
)
from PyQt5.QtGui import (
    QFont, QColor, QTextCharFormat,
    QSyntaxHighlighter, QTextCursor
)
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi


# ─────────────────────────────────────────────────────────────
# PALETA DE CORES
# ─────────────────────────────────────────────────────────────
C = {
    # Fundos
    "bg":           "#0D1320",   # fundo geral — cinza-azul muito escuro
    "surface":      "#17202c",   # superfície de painéis
    "surface2":     "#11161f",   # superfície secundária (inputs, células)
    "surface3":     "#1A1F29",   # hover / raised
    "border":       "#202835",   # bordas subtis

    # Instrução URM (cores saturadas sobre fundo escuro)
    "red":          "#f75959",   # Z   
    "green":        "#3ff180",   # S   
    "blue":         "#3f90f3",   # T  
    "orange":       "#f7882d",   # J  

    # Semânticos
    "success":      "#4ade80",
    "error":        "#f87171",
    "warning":      "#fbbf24",
    "info":         "#60a5fa",
    "purple":       "#a78bfa",

    # Texto
    "text":         "#e5e7eb",   # texto principal
    "text_dim":     "#9ca3af",   # texto secundário
    "text_muted":   "#6b7280",   # texto muito apagado
    "white":        "#f9fafb",
}

# Cor da instrução
INSTR_COLOR = {
    "Z": C["red"],
    "S": C["green"],
    "T": C["blue"],
    "J": C["orange"],
}

# ─────────────────────────────────────────────────────────────
# STYLESHEET DARK MODE GLOBAL
# ─────────────────────────────────────────────────────────────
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

/* ── GroupBox ── */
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

/* ── Editor de texto ── */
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

/* ── Botões base ── */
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

/* ── Botão Executar ── */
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

/* ── Botão Passo a Passo ── */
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

/* ── Botão Parar ── */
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

/* ── Botão Reset ── */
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

/* ── Botão Limpar log ── */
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

/* ── SpinBox ── */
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

/* ── Abas ── */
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

/* ── Tabela ── */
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

/* ── ComboBox ── */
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

/* ── Scrollbars ── */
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

/* ── Status Bar ── */
QStatusBar {{
    background-color: {C["surface"]};
    color: {C["text_muted"]};
    border-top: 1px solid {C["border"]};
    font-size: 11px;
    font-family: 'Consolas', monospace;
    padding: 2px 8px;
}}

/* ── Tooltip ── */
QToolTip {{
    background-color: {C["surface3"]};
    color: {C["white"]};
    border: 1px solid {C["border"]};
    border-radius: 4px;
    padding: 6px 10px;
    font-size: 12px;
}}
"""


# ─────────────────────────────────────────────────────────────
# EXEMPLOS PRÉ-CARREGADOS
# ─────────────────────────────────────────────────────────────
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
J(2,1,5)
S(2)
T(1,3)
J(4,2,10)
S(5)
S(4)
J(1,1,5)
T(5,1)
S(3)
J(1,1,2)
T(3,1)
Z(1)""",
        "desc": "Calcula o factorial de x. Entrada: R1=x. Saida: R1=x!. ATENCAO: pode nao terminar para valores grandes."
    },
    "monus(x,y)  —  Subtracção truncada": {
        "code": """// monus(x,y) = max(x-y, 0)
J(2,1,5)
S(3)
S(2)
J(1,1,1)
T(3,1)
Z(1)""",
        "desc": "Subtaccao truncada: devolve x-y se x>=y, 0 caso contrario. Entrada: R1=x, R2=y. Saida: R1=max(x-y,0)."
    },
    "max(x,y)  —  Máximo": {
        "code": """// max(x,y)
J(2,1,5)
S(3)
S(1)
J(1,1,1)
T(2,1)
T(3,1)""",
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

# ─────────────────────────────────────────────────────────────
# MOTOR DA MÁQUINA URM
# ─────────────────────────────────────────────────────────────
class URMMachine:
    """
    Motor de execução da Máquina URM (Unlimited Register Machine).
    Interpreta as instruções Z, S, T, J.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self.instructions = []      # lista de tuplos (tipo, args)
        self.raw_lines = []         # linhas de texto originais
        self.registers = {}         # dict: indice -> valor
        self.pc = 1                 # program counter (1-indexed)
        self.step_count = 0
        self.halted = False
        self.error = None

    def load_program(self, text: str):
        """Faz o parse do texto do programa."""
        self.reset()
        self.raw_lines = text.splitlines()
        for line in self.raw_lines:
            line = line.strip()
            # Remove comentários
            comment_pos = -1
            for marker in ("//", "#"):
                p = line.find(marker)
                if p != -1 and (comment_pos == -1 or p < comment_pos):
                    comment_pos = p
            if comment_pos != -1:
                line = line[:comment_pos].strip()
            if not line:
                continue
            parsed = self._parse_instruction(line)
            if parsed is None:
                self.error = f"Instrucao invalida: {line}"
                return False
            self.instructions.append(parsed)
        self.halted = len(self.instructions) == 0
        return True

    def _parse_instruction(self, line: str):
        """Parse de uma instrução. Devolve (tipo, args) ou None."""
        m = re.match(r'^\s*([ZSTJ])\s*\(\s*(\d+)\s*(?:,\s*(\d+)\s*(?:,\s*(\d+)\s*)?)?\)\s*$', line, re.IGNORECASE)
        if not m:
            return None
        op = m.group(1).upper()
        a1 = int(m.group(2))
        a2 = int(m.group(3)) if m.group(3) else None
        a3 = int(m.group(4)) if m.group(4) else None
        if op == 'Z':
            return ('Z', (a1,))
        elif op == 'S':
            return ('S', (a1,))
        elif op == 'T':
            if a2 is None:
                return None
            return ('T', (a1, a2))
        elif op == 'J':
            if a2 is None or a3 is None:
                return None
            return ('J', (a1, a2, a3))
        return None

    def _get_reg(self, idx: int) -> int:
        return self.registers.get(idx, 0)

    def _set_reg(self, idx: int, val: int):
        self.registers[idx] = val

    def set_initial_registers(self, values: dict):
        """Define valores iniciais dos registos (dict {indice: valor})."""
        for k, v in values.items():
            self.registers[k] = v

    def step(self) -> dict:
        """
        Executa uma instrução.
        Devolve dict com info sobre o passo executado.
        Se halted ou error, retorna None.
        """
        if self.halted or self.error:
            return None

        if self.pc < 1 or self.pc > len(self.instructions):
            self.halted = True
            return None

        op, args = self.instructions[self.pc - 1]
        old_regs = dict(self.registers)

        self.step_count += 1
        changed_reg = None
        jump_taken = False
        description = ""

        if op == 'Z':
            n = args[0]
            self._set_reg(n, 0)
            changed_reg = n
            description = f"Z({n})  —  R{n} = 0"
            self.pc += 1

        elif op == 'S':
            n = args[0]
            self._set_reg(n, self._get_reg(n) + 1)
            changed_reg = n
            description = f"S({n})  —  R{n} += 1  (agora {self._get_reg(n)})"
            self.pc += 1

        elif op == 'T':
            m, n = args
            self._set_reg(n, self._get_reg(m))
            changed_reg = n
            description = f"T({m},{n})  —  R{n} = R{m} = {self._get_reg(n)}"
            self.pc += 1

        elif op == 'J':
            m, n, q = args
            if self._get_reg(m) == self._get_reg(n):
                self.pc = q
                jump_taken = True
                description = f"J({m},{n},{q})  —  R{m}=R{n}, salta para I{q}"
            else:
                self.pc += 1
                description = f"J({m},{n},{q})  —  R{m}!=R{n}, continua"

        # Terminação: na URM, se o PC apontar para fora do programa
        # (PC < 1 ou PC > I, onde I é o nº de instruções), o simulador termina.
        if self.pc < 1 or self.pc > len(self.instructions):
            self.halted = True
            description += f"  [FIM DO PROGRAMA: PC={self.pc} fora de 1..{len(self.instructions)}]"

        return {
            "op": op,
            "args": args,
            "registers_before": old_regs,
            "changed_reg": changed_reg,
            "jump_taken": jump_taken,
            "pc": self.pc,
            "step": self.step_count,
            "description": description,
        }

    def run_until_halt(self, max_steps=10000):
        """Executa até parar ou atingir max_steps."""
        results = []
        while not self.halted and self.error is None and self.step_count < max_steps:
            r = self.step()
            if r:
                results.append(r)
        if self.step_count >= max_steps:
            self.error = "Limite maximo de passos atingido."
        return results

    def get_registers_snapshot(self) -> dict:
        """Devolve o estado actual dos registos."""
        return dict(self.registers)

    def get_current_instruction_text(self) -> str:
        if not self.instructions or self.halted:
            return "—"
        idx = self.pc - 1
        if 0 <= idx < len(self.raw_lines):
            return self.raw_lines[idx].strip()
        return "—"


# ─────────────────────────────────────────────────────────────
# FUNÇÕES URM  (definições das 4 instruções)
# ─────────────────────────────────────────────────────────────
class URMFunctions:
    """
    Define as quatro instruções básicas da Máquina URM.
    Cada método devolve o snippet de texto a inserir no editor.
    """

    @staticmethod
    def Z(n: int = 1) -> str:
        """
        Z(n) — Instrução Zero.
        Zera o registo Rn.
        Efeito: Rn ← 0
        """
        return f"Z({n})"

    @staticmethod
    def S(n: int = 1) -> str:
        """
        S(n) — Instrução Sucessor.
        Incrementa o registo Rn em 1.
        Efeito: Rn ← Rn + 1
        """
        return f"S({n})"

    @staticmethod
    def T(m: int = 1, n: int = 2) -> str:
        """
        T(m, n) — Instrução de Transferência.
        Copia o valor do registo Rm para o registo Rn.
        Efeito: Rn ← Rm
        """
        return f"T({m},{n})"

    @staticmethod
    def J(m: int = 1, n: int = 2, q: int = 3) -> str:
        """
        J(m, n, q) — Instrução de Salto Condicional.
        Se Rm = Rn, salta para a instrução de índice q.
        Caso contrário, avança para a instrução seguinte.
        """
        return f"J({m},{n},{q})"


# ─────────────────────────────────────────────────────────────
# SYNTAX HIGHLIGHTER
# ─────────────────────────────────────────────────────────────
class URMHighlighter(QSyntaxHighlighter):
    """Coloração de sintaxe para programas URM no editor."""

    def __init__(self, document):
        super().__init__(document)

        def fmt(color, bold=False, italic=False):
            f = QTextCharFormat()
            f.setForeground(QColor(color))
            if bold:   f.setFontWeight(QFont.Bold)
            if italic: f.setFontItalic(True)
            return f

        # Ordem importa: instruções primeiro, depois números, comentários por último
        self._rules = [
            (re.compile(r'\bZ\b', re.IGNORECASE), fmt(INSTR_COLOR["Z"], bold=True)),
            (re.compile(r'\bS\b', re.IGNORECASE), fmt(INSTR_COLOR["S"], bold=True)),
            (re.compile(r'\bT\b', re.IGNORECASE), fmt(INSTR_COLOR["T"], bold=True)),
            (re.compile(r'\bJ\b', re.IGNORECASE), fmt(INSTR_COLOR["J"], bold=True)),
            (re.compile(r'\b\d+\b'),               fmt("#93c5fd")),        # números — azul pálido
            (re.compile(r'[(),]'),                  fmt(C["text_muted"])), # parênteses
            (re.compile(r'(//|#).*$'),              fmt(C["text_muted"], italic=True)),  # comentários
        ]

    def highlightBlock(self, text):
        for pattern, fmt in self._rules:
            for m in pattern.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)


# ─────────────────────────────────────────────────────────────
# EDITOR URM PERSONALIZADO
# ─────────────────────────────────────────────────────────────
class URMEditor(QPlainTextEdit):
    """
    Editor com syntax highlighting e destaque da linha actual.
    Método insert_snippet() usado pelos botões de inserção.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFont(QFont("Consolas", 13))
        self.setTabStopDistance(28)
        self.setPlaceholderText(
            "// Escreva aqui o seu programa URM\n"
            "// Exemplo — f(x,y) = x + y:\n"
            "J(3,2,5)\n"
            "S(1)\n"
            "S(3)\n"
            "J(1,1,1)"
        )
        # Syntax highlighter
        self._highlighter = URMHighlighter(self.document())

        # Cor da linha actual (azul escuro translúcido)
        self._line_color = QColor(C["blue"] + "18")
        self.cursorPositionChanged.connect(self._highlight_current_line)
        self._highlight_current_line()

    def insert_snippet(self, snippet: str):
        """Insere uma instrução URM na posição do cursor e desce uma linha."""
        self.insertPlainText(snippet + "\n")
        self.setFocus()

    def _highlight_current_line(self):
        sel = QTextEdit.ExtraSelection()
        sel.format.setBackground(self._line_color)
        sel.format.setProperty(QTextCharFormat.FullWidthSelection, True)
        sel.cursor = self.textCursor()
        sel.cursor.clearSelection()
        self.setExtraSelections([sel])


# ─────────────────────────────────────────────────────────────
# CÉLULA DE REGISTO
# ─────────────────────────────────────────────────────────────
class RegisterCell(QFrame):
    """Widget visual de um registo R1..R8 (nome + valor numérico)."""

    _STYLES = {
        "idle":    ("{C_surface2}", "{C_border}",  "{C_text_dim}"),
        "changed": ("{C_warning}1a", "{C_warning}", "{C_warning}"),
        "active":  ("{C_blue}1a",    "{C_blue}",    "{C_blue}"),
    }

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


# ─────────────────────────────────────────────────────────────
# JANELA PRINCIPAL
# ─────────────────────────────────────────────────────────────
class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # 1. Carregar layout do Qt Designer
        loadUi("urm_interface.ui", self)

        # 2. Aplicar dark stylesheet
        self.setStyleSheet(DARK_STYLESHEET)

        # 3. Substituir widgets genéricos por versões personalizadas
        self._replace_editor()
        self._replace_register_frames()

        # 4. Estilos dinâmicos (não definíveis no .ui)
        self._style_header()
        self._style_insert_buttons()
        self._style_labels()

        # 5. Preencher aba de referência
        self._populate_reference()

        # 6. Ligar botões de inserção → editor
        self._connect_insert_buttons()

        # 7. Ligar exemplos
        self._connect_examples()

        # 8. Ligar controlos de execução
        self._connect_controls()

        # 9. Criar motor URM
        self.machine = URMMachine()

        # 10. Timer para execução automática
        self.auto_timer = None
        self.auto_running = False

        # 11. Status bar inicial
        self.statusBar().showMessage(
            "   Pronto — Carregue um exemplo ou escreva o seu programa URM."
        )

    # ─── Botões de inserção das funções URM ──────────────────

    def _connect_insert_buttons(self):
        """
        Cada botão insere o snippet da função URM correspondente
        directamente no cursor do editor.
        """
        self.btn_insert_z.clicked.connect(
            lambda: self.editor.insert_snippet(URMFunctions.Z())
        )
        self.btn_insert_s.clicked.connect(
            lambda: self.editor.insert_snippet(URMFunctions.S())
        )
        self.btn_insert_t.clicked.connect(
            lambda: self.editor.insert_snippet(URMFunctions.T())
        )
        self.btn_insert_j.clicked.connect(
            lambda: self.editor.insert_snippet(URMFunctions.J())
        )

    # ─── Substituição de widgets ─────────────────────────────

    def _replace_editor(self):
        """Troca o QPlainTextEdit do .ui pelo URMEditor personalizado."""
        old = self.findChild(QPlainTextEdit, "editor")
        if not old:
            return
        parent = old.parentWidget()
        layout = parent.layout()
        idx    = layout.indexOf(old)
        layout.removeWidget(old)
        old.deleteLater()
        self.editor = URMEditor(parent)
        layout.insertWidget(idx, self.editor, 1)

    def _replace_register_frames(self):
        """Troca os QFrame placeholders por RegisterCell."""
        layout = self.grp_registers_live.layout()
        self.reg_cells = {}
        for i in range(1, 9):
            ph = self.findChild(QFrame, f"reg_frame_{i}")
            if not ph:
                continue
            idx = layout.indexOf(ph)
            layout.removeWidget(ph)
            ph.deleteLater()
            cell = RegisterCell(i, self.grp_registers_live)
            layout.insertWidget(idx, cell)
            self.reg_cells[i] = cell

    # ─── Botões de exemplos ──────────────────────────────────

    def _connect_examples(self):
        """Carregar exemplo no editor e actualizar descrição."""
        self.ex_combo.currentIndexChanged.connect(self._update_example_desc)
        self.btn_load_example.clicked.connect(self._load_example)
        self._update_example_desc()

    def _update_example_desc(self):
        text = self.ex_combo.currentText()
        info = EXAMPLES.get(text)
        if info:
            self.lbl_ex_desc.setText(info["desc"])

    def _load_example(self):
        text = self.ex_combo.currentText()
        info = EXAMPLES.get(text)
        if info and info["code"]:
            self.editor.setPlainText(info["code"].strip())
            self.statusBar().showMessage(f"   Exemplo carregado: {text}")
        self._refresh_program_table()

    # ─── Controlos de execução ───────────────────────────────

    def _connect_controls(self):
        self.btn_run.clicked.connect(self._run_program)
        self.btn_step.clicked.connect(self._step_program)
        self.btn_stop.clicked.connect(self._stop_program)
        self.btn_reset.clicked.connect(self._reset_program)
        self.btn_clear_log.clicked.connect(self._clear_log)

    def _load_current_program(self) -> bool:
        """Carrega o texto do editor no motor URM. Retorna True se OK."""
        text = self.editor.toPlainText()
        if not text.strip():
            self._log("ERRO: Nenhum programa no editor.")
            self.statusBar().showMessage("   ERRO: Editor vazio.")
            return False

        # Ler valores iniciais dos registos
        init_regs = {}
        for i in range(1, 7):
            spin = getattr(self, f"spin_r{i}", None)
            if spin:
                init_regs[i] = spin.value()

        ok = self.machine.load_program(text)
        if not ok:
            self._log(f"ERRO: {self.machine.error}")
            self.statusBar().showMessage(f"   ERRO: {self.machine.error}")
            return False

        self.machine.set_initial_registers(init_regs)
        self._refresh_program_table()
        self._update_ui()
        self._log("Programa carregado com sucesso.")
        return True

    def _run_program(self):
        if self.auto_running:
            return
        if not self._load_current_program():
            return

        self.auto_running = True
        self._set_controls_running(True)
        self._log("--- Execucao automatica iniciada ---")

        # Usa um QTimer para não bloquear a UI
        self.auto_timer = self.startTimer(30)  # 30ms entre passos

    def timerEvent(self, event):
        if not self.auto_running:
            return
        steps_this_frame = 0
        max_per_frame = 20
        while steps_this_frame < max_per_frame and not self.machine.halted and not self.machine.error:
            result = self.machine.step()
            if result:
                self._apply_step_result(result)
            steps_this_frame += 1
            if self.machine.halted or self.machine.error:
                break

        if self.machine.halted or self.machine.error:
            self._stop_auto_run()
            if self.machine.error:
                self._log(f"ERRO: {self.machine.error}")
                self.statusBar().showMessage(f"   ERRO: {self.machine.error}")
            else:
                self._log("--- Programa terminado ---")
                self.statusBar().showMessage("   Programa concluido com sucesso.")
                # destaca o resultado
                r1 = self.machine.registers.get(1, 0)
                if r1 is not None:
                    self.lbl_stat_tip.setText(f"● Resultado (R1) = {r1}")

    def _stop_auto_run(self):
        if self.auto_timer:
            self.killTimer(self.auto_timer)
            self.auto_timer = None
        self.auto_running = False
        self._set_controls_running(False)
        self._update_ui()

    def _stop_program(self):
        if self.auto_running:
            self._log("--- Execucao interrompida pelo utilizador ---")
            self.statusBar().showMessage("   Execucao interrompida.")
        self._stop_auto_run()

    def _step_program(self):
        if self.auto_running:
            return
        if self.machine.halted and self.machine.step_count > 0:
            # Auto-reload e começa de novo
            if not self._load_current_program():
                return
            self._log("--- Programa reiniciado para passo-a-passo ---")

        if self.machine.step_count == 0:
            if not self._load_current_program():
                return
            self._log("--- Execucao passo-a-passo iniciada ---")

        result = self.machine.step()
        if result:
            self._apply_step_result(result)
            self._update_ui()

        if self.machine.halted:
            self._log("--- Programa terminado ---")
            self.statusBar().showMessage("   Programa concluido com sucesso.")
            r1 = self.machine.registers.get(1, 0)
            if r1 is not None:
                self.lbl_stat_tip.setText(f"● Resultado (R1) = {r1}")

    def _reset_program(self):
        self._stop_auto_run()
        self.machine.reset()
        # Restaurar registos visuais para 0
        for i in range(1, 9):
            if i in self.reg_cells:
                self.reg_cells[i].set_value(0, "idle")
        self._refresh_program_table()
        self._update_ui()
        self.lbl_stat_tip.setText("● R1 contem o resultado final")
        self.log_text.clear()
        self._log("Simulador reiniciado.")
        self.statusBar().showMessage("   Simulador reiniciado. Pronto para novo programa.")

    def _apply_step_result(self, result):
        """Aplica o resultado de um passo à UI."""
        pc = result["pc"]
        desc = result["description"]
        self._log(f"[{result['step']}] {desc} (PC → {pc})")

        # Actualiza registos visualmente
        snapshot = self.machine.get_registers_snapshot()
        for i in range(1, 9):
            if i in self.reg_cells:
                val = snapshot.get(i, 0)
                state = "changed" if result["changed_reg"] == i else "idle"
                self.reg_cells[i].set_value(val, state)

        # Destaca linha na tabela (próxima instrução a executar)
        self._highlight_program_line(pc)

        # Actualiza stats
        self._update_stats(result)

        # PC/label/linha destacados agora têm a mesma semântica:
        # pc retornado pelo motor = próxima instrução a executar.

        # Highlight e PC visual devem representar a próxima instrução a executar.
        # (O pc retornado pelo motor já é o próximo PC.)

    def _refresh_program_table(self):
        """Re-popula a tabela de programa com as instruções actuais."""
        self.prog_table.setRowCount(0)
        text = self.editor.toPlainText()
        lines = text.splitlines()
        row = 0
        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue
            # Verifica se é instrução válida (para mostrar tipo)
            parsed = None
            for marker in ("//", "#"):
                p = stripped.find(marker)
                if p != -1:
                    stripped_clean = stripped[:p].strip()
                    if stripped_clean:
                        parsed = self.machine._parse_instruction(stripped_clean) if hasattr(self.machine, '_parse_instruction') else None
                    break
            else:
                parsed = self.machine._parse_instruction(stripped) if hasattr(self.machine, '_parse_instruction') else None

            self.prog_table.insertRow(row)
            # Nº
            item_num = QTableWidgetItem(str(row + 1))
            item_num.setTextAlignment(Qt.AlignCenter)
            self.prog_table.setItem(row, 0, item_num)
            # Instrução
            self.prog_table.setItem(row, 1, QTableWidgetItem(line.rstrip()))
            # Tipo
            tipo = ""
            if parsed:
                tipo = {"Z": "Zero", "S": "Sucessor", "T": "Transferencia", "J": "Salto"}.get(parsed[0], parsed[0])
            else:
                tipo = "—" if any(m in line for m in ["//", "#"]) else "?"
            item_tipo = QTableWidgetItem(tipo)
            item_tipo.setTextAlignment(Qt.AlignCenter)
            self.prog_table.setItem(row, 2, item_tipo)
            row += 1

    def _highlight_program_line(self, pc: int):
        """Destaca a linha do PC actual na tabela."""
        self.prog_table.clearSelection()
        if pc and 1 <= pc <= self.prog_table.rowCount():
            self.prog_table.selectRow(pc - 1)

    def _update_ui(self):
        """Actualiza labels de estado."""
        pc = self.machine.pc if not self.machine.halted else "FIM"
        self.lbl_pc.setText(f"PC: {pc}")
        self.lbl_status.setText("● Parado" if self.machine.halted or self.machine.step_count == 0 else "● Executando")
        self._update_stats()

    def _update_stats(self, result=None):
        """Actualiza as estatísticas na barra inferior."""
        self.lbl_stat_steps.setText(f"Passos: {self.machine.step_count}")
        if result:
            instr_text = self.machine.get_current_instruction_text() if not self.machine.halted else "—"
            # Mostra a instrução actual (antes do passo) ou a última executada
            self.lbl_stat_instr.setText(f"Instrucao actual: {result.get('description', '—')}")
        else:
            self.lbl_stat_instr.setText("Instrucao actual: —")
        r1 = self.machine.registers.get(1, 0)
        self.lbl_stat_r1.setText(f"Resultado (R1): {r1}")

    def _set_controls_running(self, running: bool):
        """Activa/desactiva botões durante execução automática."""
        self.btn_run.setEnabled(not running)
        self.btn_step.setEnabled(not running)
        self.btn_stop.setEnabled(running)
        self.btn_reset.setEnabled(not running)
        self.btn_load_example.setEnabled(not running)
        self.ex_combo.setEnabled(not running)
        self.editor.setReadOnly(running)

    def _log(self, message: str):
        """Adiciona uma linha ao log."""
        self.log_text.append(message)
        # Auto-scroll to bottom
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def _clear_log(self):
        self.log_text.clear()
        self._log("Log limpo.")

    # ─── Estilos dinâmicos ───────────────────────────────────

    def _style_header(self):
        # Fundo do header
        header = getattr(self, 'header_widget', None)
        if header is not None:
            header.setStyleSheet(
                f"background: {C['surface']};"
                f"border-bottom: 1px solid {C['border']};"
            )
        # Badge URM — gradiente roxo/azul
        self.lbl_badge.setStyleSheet(f"""
            background: qlineargradient(
                x1:0, y1:0, x2:1, y2:1,
                stop:0 {C['blue']}, stop:1 {C['purple']});
            color: #fff;
            font-weight: bold;
            font-size: 14px;
            border-radius: 8px;
            font-family: 'Consolas', monospace;
        """)
        # Título
        self.lbl_title.setStyleSheet(
            f"font-size: 17px; font-weight: bold; color: {C['white']};"
        )
        # Separador e subtítulo
        self.lbl_sep.setStyleSheet(f"color: {C['text_muted']}; font-size: 16px;")
        self.lbl_subtitle.setStyleSheet(f"color: {C['text_muted']}; font-size: 11px;")
        # Badges Z / S / T / J
        for attr, color in [
            ("lbl_badge_z", C["red"]),
            ("lbl_badge_s", C["green"]),
            ("lbl_badge_t", C["blue"]),
            ("lbl_badge_j", C["orange"]),
        ]:
            lbl = getattr(self, attr, None)
            if lbl:
                lbl.setStyleSheet(f"""
                    background: {color}22;
                    border: 1px solid {color}77;
                    color: {color};
                    font-weight: bold;
                    font-size: 12px;
                    border-radius: 5px;
                    font-family: 'Consolas', monospace;
                """)

    def _style_insert_buttons(self):
        """Cada botão de inserção herda a cor da sua instrução."""
        for name, color in [
            ("btn_insert_z", C["red"]),
            ("btn_insert_s", C["green"]),
            ("btn_insert_t", C["blue"]),
            ("btn_insert_j", C["orange"]),
        ]:
            btn = getattr(self, name, None)
            if btn:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {color}1a;
                        border: 1px solid {color}55;
                        color: {color};
                        font-family: 'Consolas', monospace;
                        font-size: 11px;
                        font-weight: bold;
                        border-radius: 4px;
                        padding: 2px 8px;
                        min-height: 0;
                    }}
                    QPushButton:hover {{
                        background: {color}33;
                        border-color: {color};
                    }}
                    QPushButton:pressed {{
                        background: {color}44;
                    }}
                """)

    def _style_labels(self):
        """Estilos finais para labels de secção, stats e registos."""
        section = (
            f"color: {C['text_muted']}; font-size: 10px;"
            f"font-weight: bold; letter-spacing: 1px;"
        )
        muted = f"color: {C['text_muted']}; font-size: 11px;"
        mono  = (
            f"color: {C['text_dim']}; font-family: 'Consolas';"
            f"font-size: 11px;"
        )

        for name in ("lbl_prog_title", "lbl_log_title"):
            lbl = getattr(self, name, None)
            if lbl: lbl.setStyleSheet(section)

        for name in ("lbl_editor_hint", "lbl_insert", "lbl_ex_title"):
            lbl = getattr(self, name, None)
            if lbl: lbl.setStyleSheet(muted)

        for name in ("lbl_stat_steps", "lbl_stat_instr",
                     "lbl_stat_r1", "lbl_stat_tip"):
            lbl = getattr(self, name, None)
            if lbl: lbl.setStyleSheet(mono)

        # Labels R1..R6 — cor azul
        for i in range(1, 7):
            lbl = getattr(self, f"lbl_r{i}", None)
            if lbl:
                lbl.setStyleSheet(
                    f"color: {C['blue']}; font-family: 'Consolas';"
                    f"font-weight: bold; font-size: 13px;"
                )

        # PC e status
        if hasattr(self, "lbl_pc"):
            self.lbl_pc.setStyleSheet(
                f"color: {C['blue']}; font-family: 'Consolas';"
                f"font-weight: bold; font-size: 13px;"
            )
        if hasattr(self, "lbl_status"):
            self.lbl_status.setStyleSheet(
                f"color: {C['text_muted']}; font-size: 12px;"
            )

        # Descrição do exemplo
        if hasattr(self, "lbl_ex_desc"):
            self.lbl_ex_desc.setStyleSheet(
                f"color: {C['text_dim']}; font-size: 12px;"
                f"background: {C['surface2']};"
                f"border-radius: 6px; padding: 8px;"
                f"border: 1px solid {C['border']};"
            )

        # Barra de estatísticas
        if hasattr(self, "stats_bar"):
            self.stats_bar.setStyleSheet(
                f"background: {C['surface']};"
                f"border-top: 1px solid {C['border']};"
            )

    # ─── Aba de Referência ───────────────────────────────────

    def _populate_reference(self):
        ref = getattr(self, "ref_text", None)
        if not ref:
            return

        def card(sig, desc, effect, example, color):
            return f"""
            <div style="
                border-left: 4px solid {color};
                background: {color}0f;
                border-radius: 0 8px 8px 0;
                padding: 10px 14px;
                margin-bottom: 12px;
            ">
                <b style="color: {color}; font-size: 15px;">{sig}</b><br>
                <span style="color: {C['text']};">{desc}</span><br>
                <span style="color: {C['text_dim']}; font-size: 11px;">
                    Efeito: <b>{effect}</b>
                </span><br>
                <span style="color: {C['text_muted']}; font-size: 11px;">
                    Exemplo: <code style="color: {color};">{example}</code>
                </span>
            </div>"""

        ref.setHtml(f"""
        <body style="
            background: {C['surface']};
            color: {C['text']};
            font-family: 'Consolas', monospace;
            font-size: 12px;
            padding: 14px;
        ">
        <p style="
            color: {C['text_muted']};
            font-size: 10px;
            letter-spacing: 1px;
            margin-bottom: 16px;
        ">INSTRUÇÕES BÁSICAS DA MÁQUINA URM</p>

        {card("Z(n)",
              "Zera o registo Rn.",
              "Rn ← 0",
              "Z(3)  →  R3 = 0",
              C["red"])}

        {card("S(n)",
              "Incrementa o registo Rn em 1.",
              "Rn ← Rn + 1",
              "S(1)  →  R1 = R1 + 1",
              C["green"])}

        {card("T(m, n)",
              "Copia o valor de Rm para Rn.",
              "Rn ← Rm",
              "T(1,2)  →  R2 = R1",
              C["blue"])}

        {card("J(m, n, q)",
              "Se Rm = Rn, salta para a instrução q.<br>"
              "Caso contrário, avança para a instrução seguinte.",
              "PC ← q  se  Rm = Rn",
              "J(3,2,5)  →  salta para I5 se R3 = R2",
              C["orange"])}

        <p style="
            color: {C['text_muted']};
            font-size: 10px;
            letter-spacing: 1px;
            margin: 16px 0 8px;
        ">REGRAS DE SINTAXE</p>

        <div style="color: {C['text_dim']}; line-height: 2.0;">
            • Uma instrução por linha<br>
            • Índices de registo começam em
              <b style="color: {C['white']};">1</b><br>
            • Comentários com
              <code style="color: {C['text_muted']};">//</code> ou
              <code style="color: {C['text_muted']};">#</code><br>
            • Resultado final deve estar em
              <b style="color: {C['blue']};">R1</b><br>
            • O programa termina quando o PC ultrapassa a última instrução
        </div>

        <p style="
            color: {C['text_muted']};
            font-size: 10px;
            letter-spacing: 1px;
            margin: 16px 0 8px;
        ">EXEMPLO — f(x, y) = x + y</p>

        <div style="line-height: 2.2;">
            <span style="color: {C['orange']};">J(3,2,5)</span>
            <span style="color: {C['text_muted']};"> // se R3 = R2, termina</span><br>
            <span style="color: {C['green']};">S(1)</span>
            <span style="color: {C['text_muted']};"> // R1 &lt;- R1 + 1</span><br>
            <span style="color: {C['green']};">S(3)</span>
            <span style="color: {C['text_muted']};"> // R3 &lt;- R3 + 1  (contador)</span><br>
            <span style="color: {C['orange']};">J(1,1,1)</span>
            <span style="color: {C['text_muted']};"> // loop incondicional</span>
        </div>

        <div style="color: {C['text_muted']}; font-size: 11px; margin-top: 8px;">
            Entrada: R1 = x, R2 = y &nbsp;·&nbsp; Saída: R1 = x + y
        </div>

        </body>
        """)


# ─────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
