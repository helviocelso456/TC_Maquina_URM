from PyQt5.QtWidgets import (
    QMainWindow, QFrame, QPlainTextEdit,
    QTableWidgetItem
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi

from config import C, DARK_STYLESHEET, EXAMPLES
from machine import URMMachine
from functions import URMFunctions
from ui.editor import URMEditor
from ui.register_cell import RegisterCell


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        loadUi("urm_interface.ui", self)
        self.setStyleSheet(DARK_STYLESHEET)

        self._replace_editor()
        self._replace_register_frames()
        self._style_header()
        self._style_insert_buttons()
        self._style_labels()
        self._populate_reference()
        self._connect_insert_buttons()
        self._connect_examples()
        self._connect_controls()

        self.machine = URMMachine()
        self.auto_timer = None
        self.auto_running = False

        self.statusBar().showMessage(
            "   Pronto — Carregue um exemplo ou escreva o seu programa URM."
        )

    def _connect_insert_buttons(self):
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

    def _replace_editor(self):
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

    def _connect_examples(self):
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

    def _connect_controls(self):
        self.btn_run.clicked.connect(self._run_program)
        self.btn_step.clicked.connect(self._step_program)
        self.btn_stop.clicked.connect(self._stop_program)
        self.btn_reset.clicked.connect(self._reset_program)
        self.btn_clear_log.clicked.connect(self._clear_log)

    def _load_current_program(self) -> bool:
        text = self.editor.toPlainText()
        if not text.strip():
            self._log("ERRO: Nenhum programa no editor.")
            self.statusBar().showMessage("   ERRO: Editor vazio.")
            return False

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

        self.auto_timer = self.startTimer(30)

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
        pc = result["pc"]
        desc = result["description"]
        self._log(f"[{result['step']}] {desc} (PC → {pc})")

        snapshot = self.machine.get_registers_snapshot()
        for i in range(1, 9):
            if i in self.reg_cells:
                val = snapshot.get(i, 0)
                state = "changed" if result["changed_reg"] == i else "idle"
                self.reg_cells[i].set_value(val, state)

        self._highlight_program_line(pc)
        self._update_stats(result)

    def _refresh_program_table(self):
        self.prog_table.setRowCount(0)
        text = self.editor.toPlainText()
        lines = text.splitlines()
        row = 0
        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue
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
            item_num = QTableWidgetItem(str(row + 1))
            item_num.setTextAlignment(Qt.AlignCenter)
            self.prog_table.setItem(row, 0, item_num)
            self.prog_table.setItem(row, 1, QTableWidgetItem(line.rstrip()))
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
        self.prog_table.clearSelection()
        if pc and 1 <= pc <= self.prog_table.rowCount():
            self.prog_table.selectRow(pc - 1)

    def _update_ui(self):
        pc = self.machine.pc if not self.machine.halted else "FIM"
        self.lbl_pc.setText(f"PC: {pc}")
        self.lbl_status.setText("● Parado" if self.machine.halted or self.machine.step_count == 0 else "● Executando")
        self._update_stats()

    def _update_stats(self, result=None):
        self.lbl_stat_steps.setText(f"Passos: {self.machine.step_count}")
        if result:
            instr_text = self.machine.get_current_instruction_text() if not self.machine.halted else "—"
            self.lbl_stat_instr.setText(f"Instrucao actual: {result.get('description', '—')}")
        else:
            self.lbl_stat_instr.setText("Instrucao actual: —")
        r1 = self.machine.registers.get(1, 0)
        self.lbl_stat_r1.setText(f"Resultado (R1): {r1}")

    def _set_controls_running(self, running: bool):
        self.btn_run.setEnabled(not running)
        self.btn_step.setEnabled(not running)
        self.btn_stop.setEnabled(running)
        self.btn_reset.setEnabled(not running)
        self.btn_load_example.setEnabled(not running)
        self.ex_combo.setEnabled(not running)
        self.editor.setReadOnly(running)

    def _log(self, message: str):
        self.log_text.append(message)
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def _clear_log(self):
        self.log_text.clear()
        self._log("Log limpo.")

    def _style_header(self):
        header = getattr(self, 'header_widget', None)
        if header is not None:
            header.setStyleSheet(
                f"background: {C['surface']};"
                f"border-bottom: 1px solid {C['border']};"
            )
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
        self.lbl_title.setStyleSheet(
            f"font-size: 17px; font-weight: bold; color: {C['white']};"
        )
        self.lbl_sep.setStyleSheet(f"color: {C['text_muted']}; font-size: 16px;")
        self.lbl_subtitle.setStyleSheet(f"color: {C['text_muted']}; font-size: 11px;")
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

        for i in range(1, 7):
            lbl = getattr(self, f"lbl_r{i}", None)
            if lbl:
                lbl.setStyleSheet(
                    f"color: {C['blue']}; font-family: 'Consolas';"
                    f"font-weight: bold; font-size: 13px;"
                )

        if hasattr(self, "lbl_pc"):
            self.lbl_pc.setStyleSheet(
                f"color: {C['blue']}; font-family: 'Consolas';"
                f"font-weight: bold; font-size: 13px;"
            )
        if hasattr(self, "lbl_status"):
            self.lbl_status.setStyleSheet(
                f"color: {C['text_muted']}; font-size: 12px;"
            )

        if hasattr(self, "lbl_ex_desc"):
            self.lbl_ex_desc.setStyleSheet(
                f"color: {C['text_dim']}; font-size: 12px;"
                f"background: {C['surface2']};"
                f"border-radius: 6px; padding: 8px;"
                f"border: 1px solid {C['border']};"
            )

        if hasattr(self, "stats_bar"):
            self.stats_bar.setStyleSheet(
                f"background: {C['surface']};"
                f"border-top: 1px solid {C['border']};"
            )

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
