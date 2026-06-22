import re
from PyQt5.QtGui import QSyntaxHighlighter, QTextCharFormat, QFont, QColor
from config import C, INSTR_COLOR


class URMHighlighter(QSyntaxHighlighter):

    def __init__(self, document):
        super().__init__(document)

        def fmt(color, bold=False, italic=False):
            f = QTextCharFormat()
            f.setForeground(QColor(color))
            if bold:   f.setFontWeight(QFont.Bold)
            if italic: f.setFontItalic(True)
            return f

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
        for pattern, fmt in self._rules:
            for m in pattern.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)
