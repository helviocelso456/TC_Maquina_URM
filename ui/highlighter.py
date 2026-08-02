import re
from PyQt5.QtGui import QSyntaxHighlighter, QTextCharFormat, QFont, QColor
from config import C, INSTR_COLOR


# Realce sintatico para codigo URM no editor
class URMHighlighter(QSyntaxHighlighter):

    def __init__(self, document):
        # Define padroes regex e formatos de cor para codigo URM
        super().__init__(document)

        def fmt(color, bold=False, italic=False):
            # Cria um formato de texto para o realce
            f = QTextCharFormat()
            f.setForeground(QColor(color))
            if bold:   f.setFontWeight(QFont.Bold)
            if italic: f.setFontItalic(True)
            return f

        # Regras de realce: cada padrao regex com o respectivo formato
        self._rules = [
            (re.compile(r'\bZ\b', re.IGNORECASE), fmt(INSTR_COLOR["Z"], bold=True)),
            (re.compile(r'\bS\b', re.IGNORECASE), fmt(INSTR_COLOR["S"], bold=True)),
            (re.compile(r'\bT\b', re.IGNORECASE), fmt(INSTR_COLOR["T"], bold=True)),
            (re.compile(r'\bJ\b', re.IGNORECASE), fmt(INSTR_COLOR["J"], bold=True)),
            (re.compile(r'\b\d+\b'),               fmt("#93c5fd")),
            (re.compile(r'[(),]'),                  fmt(C["text_muted"])),
            (re.compile(r'(//|#).*$'),              fmt(C["text_muted"], italic=True)),
        ]

    def highlightBlock(self, text):
        # Aplica o realce a um bloco de texto (chamado automaticamente pelo Qt)
        for pattern, fmt in self._rules:
            for m in pattern.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)
