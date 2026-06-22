from PyQt5.QtWidgets import QPlainTextEdit, QTextEdit
from PyQt5.QtGui import QFont, QTextCharFormat, QColor
from PyQt5.QtCore import Qt
from config import C
from ui.highlighter import URMHighlighter


class URMEditor(QPlainTextEdit):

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
        self._highlighter = URMHighlighter(self.document())

        self._line_color = QColor(C["blue"] + "18")
        self.cursorPositionChanged.connect(self._highlight_current_line)
        self._highlight_current_line()

    def insert_snippet(self, snippet: str):
        self.insertPlainText(snippet + "\n")
        self.setFocus()

    def _highlight_current_line(self):
        sel = QTextEdit.ExtraSelection()
        sel.format.setBackground(self._line_color)
        sel.format.setProperty(QTextCharFormat.FullWidthSelection, True)
        sel.cursor = self.textCursor()
        sel.cursor.clearSelection()
        self.setExtraSelections([sel])
