from PyQt5.QtWidgets import (
    QMainWindow, QFrame, QPlainTextEdit,
    QTableWidgetItem, QWidget, QPushButton,
    QVBoxLayout, QHBoxLayout, QGridLayout, QScrollArea,
    QComboBox, QSpinBox, QLabel, QGroupBox, QLineEdit
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.uic import loadUi

from config import C, DARK_STYLESHEET, EXAMPLES
from machine import URMMachine
from functions import URMFunctions
from program_generator import URMGenerator
from expression_evaluator import ExpressionEvaluator
from ui.editor import URMEditor
from ui.register_cell import RegisterCell



# Janela principal da aplicacao simuladora URM
class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Carrega o layout a partir do ficheiro .ui do Qt Designer
        loadUi("urm_interface.ui", self)
        # Aplica o tema escuro global
        self.setStyleSheet(DARK_STYLESHEET)

        # Inicializacao dos componentes da interface
        self._replace_editor()
        self._replace_register_frames(4)
        self._style_header()
        self._style_insert_buttons()
        self._style_labels()
        self._style_log()
        self._populate_reference()
        self.machine = URMMachine()
        self._connect_insert_buttons()
        self._connect_examples()
        self._connect_controls()

        self.auto_timer = None
        self.auto_running = False

        # Expande a area de logs para ocupar mais espaco no splitter inferior
        self.bottom_splitter.setSizes([300, 600])

        self._build_calculator_tab()
        self._build_operations_section()
        self._connect_calculator()

        self.statusBar().showMessage(
            "   Pronto — Carregue um exemplo ou escreva o seu programa URM."
        )

    def _connect_insert_buttons(self):
        # Liga botoes de insercao rapida de instrucoes ao editor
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
        # Substitui o QPlainTextEdit do .ui pelo URMEditor com realce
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

    def _get_program_max_register(self) -> int:
        # Descobre o maior indice de registo usado nas instrucoes carregadas.
        # Em J(m,n,q) apenas m e n sao registos; q e o alvo do salto (linha).
        max_reg = 0
        for op, args in getattr(self.machine, 'instructions', []):
            regs = args[:2] if op == 'J' else args
            for a in regs:
                if a > max_reg:
                    max_reg = a
        return max_reg

    def _replace_register_frames(self, count: int = None):
        # Cria celulas RegisterCell dinamicamente conforme o numero de registos
        if count is None:
            count = max(self._get_program_max_register(), 4)
            if count > 16:
                count = 16

        layout = self.grp_registers_live.layout()

        # Remove celulas antigas (se houver)
        if hasattr(self, 'reg_cells'):
            for cell in self.reg_cells.values():
                layout.removeWidget(cell)
                cell.deleteLater()

        self.reg_cells = {}

        # Remove os QFrame placeholder originais (se ainda existirem)
        for i in range(1, 17):
            ph = self.findChild(QFrame, f"reg_frame_{i}")
            if ph:
                layout.removeWidget(ph)
                ph.deleteLater()

        # Cria novas celulas para R1 ate R{count}
        for i in range(1, count + 1):
            cell = RegisterCell(i, self.grp_registers_live)
            layout.insertWidget(i - 1, cell)
            self.reg_cells[i] = cell

        # Atualiza o titulo do grupo
        self.grp_registers_live.setTitle(f"REGISTOS (R1 — R{count})")

    def _connect_examples(self):
        # Inicializa botoes de exemplos e liga o botao de carregar
        self._selected_example_name = None
        self._example_buttons = {}
        self._build_example_buttons()
        self.btn_load_example.clicked.connect(self._load_selected_example)
        self._load_selected_example()

    def _build_example_buttons(self):
        # Cria botoes de grelha para todos os exemplos URM pre-definidos
        if getattr(self, "_example_buttons_ready", False):
            return

        for widget in (self.ex_combo, self.btn_load_example):
            self.examples_tab_layout.removeWidget(widget)
            widget.hide()

        scroll_area = QScrollArea(self.tab_examples)
        scroll_area.setFrameShape(QFrame.NoFrame)
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        buttons_widget = QWidget(self.tab_examples)
        buttons_layout = QGridLayout(buttons_widget)
        buttons_layout.setContentsMargins(8, 8, 8, 8)
        buttons_layout.setSpacing(6)
        buttons_layout.setColumnStretch(0, 1)
        buttons_layout.setColumnStretch(1, 1)
        buttons_layout.setColumnStretch(2, 1)
        buttons_layout.setColumnStretch(3, 1)

        button_style = """
            QPushButton {
                text-align: center;
                padding: 5px;
                border: 1px solid #4a5666;
                border-radius: 6px;
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                                stop:0 #4c5b6f, stop:1 #2f3b49);
                color: #ffffff;
                font-weight: 600;
                font-size: 10px;
                min-height: 50px;
                min-width: 50px;
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                                stop:0 #5a6b7f, stop:1 #364655);
            }
            QPushButton:pressed {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                                stop:0 #2e3b49, stop:1 #1f2a34);
            }
        """

        row, col = 0, 0
        cols_per_row = 4

        for example_name in EXAMPLES:
            short_name = self._get_example_shorthand(example_name)

            button = QPushButton(short_name, self.tab_examples)
            button.setCursor(Qt.PointingHandCursor)
            button.setStyleSheet(button_style)

            full_tooltip = f"<b>{example_name}</b><br/>{EXAMPLES[example_name]['desc']}"
            button.setToolTip(full_tooltip)

            button.clicked.connect(
                lambda checked=False, name=example_name: self._select_example(name)
            )
            self._example_buttons[example_name] = button
            buttons_layout.addWidget(button, row, col)

            col += 1
            if col >= cols_per_row:
                col = 0
                row += 1

        buttons_layout.setRowStretch(row + 1, 1)

        scroll_area.setWidget(buttons_widget)

        self.examples_tab_layout.insertWidget(
            self.examples_tab_layout.indexOf(self.lbl_ex_desc) + 1,
            scroll_area
        )

        self._example_buttons_ready = True
        self._example_scroll_area = scroll_area
        self._example_buttons_widget = buttons_widget

        # Botões de exemplo/operação antigos — substituídos pelo select
        # (calc_op) em "CONFIGURACAO DE OPERACAO". Mantidos no código
        # (não removidos) apenas ocultos, para não quebrar _select_example
        # nem o carregamento inicial do editor.
        scroll_area.hide()

    def _get_example_shorthand(self, example_name: str) -> str:
        # Abreviatura de 3 letras para cada exemplo (usada nos botoes)
        import re
        clean_name = re.sub(r'\s*—\s*.*$', '', example_name)
        clean_name = re.sub(r'\s*\[.*\]$', '', clean_name)

        special_cases = {
            "Soma": "SOM", "soma": "SOM", "f(x,y) = x + y": "SOM",
            "Multiplicação": "MUL", "multiplicação": "MUL", "f(x,y) = x * y": "MUL",
            "Subtracção": "SUB", "subtração": "SUB", "monus": "SUB",
            "Divisao": "DIV", "divisão": "DIV", "f(x,y) = x / y": "DIV",
            "Factorial": "FAT", "fatorial": "FAT", "f(x) = x!": "FAT",
            "Potenciação": "POT", "potência": "POT", "f(x,y) = x ^ y": "POT",
            "Fibonacci": "FIB", "fib(x)": "FIB",
            "Máximo": "MAX", "max": "MAX", "max(x,y)": "MAX", "máximo": "MAX",
            "Primalidade": "PRI", "primo": "PRI", "primo(x)": "PRI",
            "Igualdade": "IGU", "igual": "IGU", "igual(x,y)": "IGU",
            "Menor": "MEN", "menor": "MEN", "menor(x,y)": "MEN",
            "Máximo Divisor": "MDC", "mdc": "MDC", "mdc(x,y)": "MDC",
            "Sucessor": "SUC", "Sucessor": "SUC", "f(x) = x + 1": "SUC",
            "Raiz": "RAI", "raiz": "RAI", "raiz_quadrada": "RAI",
            "Par": "PAR", "par": "PAR", "par_impar": "PAR",
            "Quadrado": "QUA", "quadrado": "QUA", "quadrado(x)": "QUA",
            "Media": "MED", "média": "MED", "media": "MED",
            "seno(x)": "SEN",
            "cosseno(x)": "COS",
            "Personalizado": "PER", "[ Programa": "PER",
            "Soma de Tres": "SM3", "soma3": "SM3",
        }

        for key, abbr in special_cases.items():
            if key.lower() in example_name.lower():
                return abbr

        words = clean_name.split()
        if words:
            abbr = ''.join(word[0].upper() for word in words[:3] if word)
            return abbr[:3] if abbr else "???"

        return "???"

    def _update_example_desc(self, example_name=None):
        # Actualiza a descricao do exemplo seleccionado na label
        if example_name is None:
            example_name = self._selected_example_name or next(iter(EXAMPLES))

        info = EXAMPLES.get(example_name)
        if info:
            self.lbl_ex_desc.setText(info["desc"])

    def _select_example(self, example_name):
        # Selecciona um exemplo e carrega-o no editor
        self._selected_example_name = example_name
        self._update_example_desc(example_name)
        self._load_example(example_name)

    def _load_selected_example(self):
        # Carrega o exemplo actualmente seleccionado
        if self._selected_example_name:
            self._load_example(self._selected_example_name)
        else:
            self._select_example(next(iter(EXAMPLES)))

    def _load_example(self, example_name=None):
        # Carrega o codigo do exemplo no editor e actualiza a tabela
        if example_name is None:
            example_name = self._selected_example_name or next(iter(EXAMPLES))

        info = EXAMPLES.get(example_name)
        if info and info["code"]:
            self.editor.setPlainText(info["code"].strip())
            self.statusBar().showMessage(f"   Exemplo carregado: {example_name}")
        # Carrega na maquina e actualiza registos
        self.machine.load_program(self.editor.toPlainText())
        self._replace_register_frames()
        self._refresh_program_table()

    def _connect_controls(self):
        # Liga os botoes principais de execucao (run, step, stop, reset, limpar log)
        self.btn_run.clicked.connect(self._run_program)
        self.btn_step.clicked.connect(self._step_program)
        self.btn_stop.clicked.connect(self._stop_program)
        self.btn_reset.clicked.connect(self._reset_program)
        self.btn_clear_log.clicked.connect(self._clear_log)

    def _load_current_program(self) -> bool:
        # Carrega o texto do editor na maquina e define os registos iniciais
        text = self.editor.toPlainText()
        if not text.strip():
            self._log("ERRO: Nenhum programa no editor.")
            self.statusBar().showMessage("   ERRO: Editor vazio.")
            return False

        ok = self.machine.load_program(text)
        if not ok:
            self._log(f"ERRO: {self.machine.error}")
            self.statusBar().showMessage(f"   ERRO: {self.machine.error}")
            return False

        # Preserva valores actuais das celulas antes de reconstruir o painel
        old_vals = {}
        if hasattr(self, 'reg_cells'):
            for i, cell in self.reg_cells.items():
                old_vals[i] = cell.get_value()

        # Actualiza o painel de registos conforme o programa carregado
        self._replace_register_frames()

        # Restaura os valores e usa-os como registos iniciais
        init_regs = {}
        for i in range(1, self._get_program_max_register() + 1):
            if i in self.reg_cells:
                val = old_vals.get(i, 0)
                self.reg_cells[i].set_value(val, "idle")
                init_regs[i] = val
        self.machine.set_initial_registers(init_regs)

        self._refresh_program_table()
        self._update_ui()
        self._log("Programa carregado com sucesso.")
        return True

    def _run_program(self):
        # Inicia execucao automatica continua com temporizador
        if self.auto_running:
            return
        if self._op_dirty:
            self._generate_from_operation()
        if not self._load_current_program():
            return

        self.auto_running = True
        self._set_controls_running(True)
        self._log("--- Execucao automatica iniciada ---")

        self.auto_timer = self.startTimer(30)

    def timerEvent(self, event):
        # Evento do temporizador: executa varios passos por frame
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
        # Para o temporizador e termina execucao automatica
        if self.auto_timer:
            self.killTimer(self.auto_timer)
            self.auto_timer = None
        self.auto_running = False
        self._set_controls_running(False)
        self._update_ui()

    def _stop_program(self):
        # Interrompe a execucao (manual ou automatica)
        if self.auto_running:
            self._log("--- Execucao interrompida pelo utilizador ---")
            self.statusBar().showMessage("   Execucao interrompida.")
        self._stop_auto_run()

    def _step_program(self):
        # Executa uma instrucao (passo-a-passo)
        if self.auto_running:
            return
        if self._op_dirty:
            self._generate_from_operation()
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
        # Reinicia a maquina, registos, tabela e log
        self._stop_auto_run()
        self.machine.reset()
        self._replace_register_frames(4)
        for i in range(1, 5):
            if i in self.reg_cells:
                self.reg_cells[i].set_value(0, "idle")
        self._refresh_program_table()
        self._update_ui()
        self.lbl_stat_tip.setText("● R1 contem o resultado final")
        self.log_text.clear()
        self._log("Simulador reiniciado.")
        self.statusBar().showMessage("   Simulador reiniciado. Pronto para novo programa.")

    def _apply_step_result(self, result):
        # Aplica o resultado de um passo na interface (log, registos, tabela)
        pc = result["pc"]
        desc = result["description"]

        snapshot = self.machine.get_registers_snapshot()
        max_r = self._get_program_max_register()
        regs_str = "  |  " + " ".join(
            f"R{i}={snapshot.get(i, 0)}" for i in range(1, max_r + 1)
            if snapshot.get(i, 0) != 0 or result["registers_before"].get(i, 0) != 0
        ) if any(snapshot.get(i, 0) != 0 or result["registers_before"].get(i, 0) != 0 for i in range(1, max_r + 1)) else ""

        self._log(f"[{result['step']}] {desc} (PC → {pc}){regs_str}")

        for i in range(1, max_r + 1):
            if i in self.reg_cells:
                val = snapshot.get(i, 0)
                state = "changed" if result["changed_reg"] == i else "idle"
                self.reg_cells[i].set_value(val, state)

        self._highlight_program_line(pc)
        self._update_stats(result)

    def _refresh_program_table(self):
        # Reconstroi a tabela de programa com o codigo do editor
        self.prog_table.setRowCount(0)
        if not hasattr(self, "machine") or self.machine is None:
            return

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
        # Destaca a linha do programa correspondente ao PC actual
        self.prog_table.clearSelection()
        if pc and 1 <= pc <= self.prog_table.rowCount():
            self.prog_table.selectRow(pc - 1)

    def _update_ui(self):
        # Actualiza labels de estado (PC, status, estatisticas)
        pc = self.machine.pc if not self.machine.halted else "FIM"
        self.lbl_pc.setText(f"PC: {pc}")
        self.lbl_status.setText("● Parado" if self.machine.halted or self.machine.step_count == 0 else "● Executando")
        self._update_stats()

    def _update_stats(self, result=None):
        # Actualiza as estatisticas de execucao (passos, instrucao, R1)
        self.lbl_stat_steps.setText(f"Passos: {self.machine.step_count}")
        if result:
            instr_text = self.machine.get_current_instruction_text() if not self.machine.halted else "—"
            self.lbl_stat_instr.setText(f"Instrucao actual: {result.get('description', '—')}")
        else:
            self.lbl_stat_instr.setText("Instrucao actual: —")
        r1 = self.machine.registers.get(1, 0)
        self.lbl_stat_r1.setText(f"Resultado (R1): {r1}")

    def _set_controls_running(self, running: bool):
        # Activa/desactiva botoes durante execucao para evitar conflitos
        self.btn_run.setEnabled(not running)
        self.btn_step.setEnabled(not running)
        self.btn_stop.setEnabled(running)
        self.btn_reset.setEnabled(not running)
        self.btn_load_example.setEnabled(not running)
        self.ex_combo.setEnabled(not running)
        self.editor.setReadOnly(running)

    def _log(self, message: str):
        # Adiciona mensagem ao log e faz scroll automatico para o fim
        self.log_text.append(message)
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def _clear_log(self):
        # Limpa o conteudo do log
        self.log_text.clear()
        self._log("Log limpo.")

    def _build_calculator_tab(self):
        # Cria o separador da calculadora de expressoes na UI
        tab = QWidget()
        self.tab_widget.addTab(tab, "   Calculadora")

        root = QVBoxLayout(tab)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(12)

        expr_row = QHBoxLayout()
        expr_row.setSpacing(10)
        expr_label = QLabel("Expressao:")
        expr_label.setStyleSheet(f"color: {C['text']}; font-size: 12px; font-weight: bold;")
        self.calc_expr = QLineEdit()
        self.calc_expr.setPlaceholderText("ex: 2+2×3   (use * ou ×)")
        self.calc_expr.setStyleSheet(f"""
            font-size: 16px; font-weight: bold; padding: 6px 14px;
            background-color: #17202c; border: 2px solid {C['blue']};
            border-radius: 6px; color: #e5e7eb;
        """)
        self.calc_expr.setMinimumHeight(38)
        expr_row.addWidget(expr_label)
        expr_row.addWidget(self.calc_expr, 1)
        root.addLayout(expr_row)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        self.calc_btn = QPushButton("Gerar Código")
        self.calc_btn.setStyleSheet("""
            QPushButton {
                background-color: #3b82f6; color: #ffffff;
                font-size: 14px; font-weight: bold;
                padding: 10px 30px; border-radius: 6px;
                border: none;
            }
            QPushButton:hover { background-color: #2563eb; }
            QPushButton:pressed { background-color: #1d4ed8; }
        """)
        self.calc_btn.setMinimumHeight(42)
        btn_row.addWidget(self.calc_btn)

        self.calc_result = QLineEdit()
        self.calc_result.setReadOnly(True)
        self.calc_result.setStyleSheet("""
            font-size: 22px; font-weight: bold; padding: 6px 14px;
            background-color: #17202c; border: 2px solid #3b82f6;
            border-radius: 6px; color: #e5e7eb;
        """)
        self.calc_result.setMinimumHeight(42)
        self.calc_result.setPlaceholderText("Resultado")
        btn_row.addWidget(self.calc_result, 1)

        root.addLayout(btn_row)

        help_text = QLabel(
            "Escreva uma expressao aritmetica. O resultado e calculado "
            "passo a passo e o codigo URM gerado aparece no log.\n"
            "O ultimo programa URM e carregado no Editor. "
            "Pode ajustar os registos e premir 'Executar' para repetir."
        )
        help_text.setStyleSheet(f"color: {C['text_muted']}; font-size: 11px; padding: 4px 0;")
        help_text.setWordWrap(True)
        root.addWidget(help_text)

        root.addStretch()

    def _build_operations_section(self):
        # Cria a secao de configuracao de operacoes no separador exemplos
        tab = self.tab_examples
        layout = self.examples_tab_layout

        group = QGroupBox("CONFIGURACAO DE OPERACAO")
        group_layout = QVBoxLayout()
        group_layout.setSpacing(8)
        group.setLayout(group_layout)

        op_row = QHBoxLayout()
        op_row.setSpacing(10)
        op_row.addWidget(QLabel("Operacao:"))
        self.calc_op = QComboBox()
        self.calc_op.addItems(["+", "×", "-", "÷", "^", "!", "fibonacci", "raiz", "par"])
        self.calc_op.setMinimumWidth(70)
        self.calc_op.setStyleSheet("font-size: 16px; font-weight: bold; padding: 4px;")
        op_row.addWidget(self.calc_op)
        op_row.addWidget(QLabel("N. de valores:"))
        self.calc_n = QSpinBox()
        self.calc_n.setRange(1, 10)
        self.calc_n.setValue(2)
        self.calc_n.setMinimumWidth(60)
        op_row.addWidget(self.calc_n)
        op_row.addStretch()
        group_layout.addLayout(op_row)

        self.calc_inputs_group = QGroupBox("VALORES DE ENTRADA")
        self.calc_inputs_layout = QGridLayout()
        self.calc_inputs_layout.setSpacing(6)
        self.calc_inputs_group.setLayout(self.calc_inputs_layout)
        group_layout.addWidget(self.calc_inputs_group)

        self.calc_inputs = []
        self._op_dirty = False
        self._rebuild_calc_inputs()

        gen_row = QHBoxLayout()
        gen_row.setSpacing(10)
        self.calc_gen_btn = QPushButton("Gerar Programa")
        self.calc_gen_btn.setStyleSheet("""
            QPushButton {
                background-color: #3b82f6; color: #ffffff;
                font-size: 13px; font-weight: bold;
                padding: 8px 20px; border-radius: 6px;
                border: none;
            }
            QPushButton:hover { background-color: #2563eb; }
            QPushButton:pressed { background-color: #1d4ed8; }
        """)
        self.calc_gen_btn.setMinimumHeight(36)
        gen_row.addWidget(self.calc_gen_btn)
        gen_label = QLabel("Gera o programa URM e carrega no Editor. Depois prima Executar ou Passo a Passo.")
        gen_label.setStyleSheet(f"color: {C['text_muted']}; font-size: 11px;")
        gen_label.setWordWrap(True)
        gen_row.addWidget(gen_label, 1)
        group_layout.addLayout(gen_row)

        layout.insertWidget(0, group)

    def _connect_calculator(self):
        # Liga eventos da calculadora e do gerador de operacoes
        self.calc_op.currentIndexChanged.connect(self._on_calc_op_changed)
        self.calc_n.valueChanged.connect(self._on_calc_n_changed)
        self.calc_btn.clicked.connect(self._calculate)
        self.calc_expr.returnPressed.connect(self._calculate)
        self.calc_gen_btn.clicked.connect(self._generate_from_operation)

    def _mark_op_dirty(self, *args):
        # Marca que a configuracao da operacao (valores/operacao) foi alterada
        self._op_dirty = True

    def _on_calc_n_changed(self):
        # Quando o numero de valores muda, a configuracao fica desatualizada
        self._op_dirty = True
        self._rebuild_calc_inputs()

    def _on_calc_op_changed(self):
        # Actualiza campos quando o operador da calculadora muda
        self._op_dirty = True
        op = self.calc_op.currentText()
        dynamic_ops = URMGenerator.get_dynamic_ops()
        if op in dynamic_ops:
            self.calc_n.setEnabled(True)
        else:
            self.calc_n.setEnabled(False)
            # Operacoes unarias: 1 valor
            if op in ("!", "fibonacci", "raiz", "primo", "quad", "par"):
                self.calc_n.setValue(1)
            elif op == "soma3":
                self.calc_n.setValue(3)
            else:
                self.calc_n.setValue(2)
        self._rebuild_calc_inputs()

    def _rebuild_calc_inputs(self):
        # Reconstroi os campos de entrada de valores da calculadora
        for w in self.calc_inputs:
            if isinstance(w, QWidget):
                self.calc_inputs_layout.removeWidget(w)
                w.deleteLater()
        self.calc_inputs.clear()

        n = self.calc_n.value()
        cols = 4
        for i in range(n):
            row_idx = i // cols
            col_idx = i % cols
            lbl = QLabel(f"Valor {i+1}:")
            lbl.setStyleSheet(f"color: {C['text']}; font-size: 12px;")
            spin = QSpinBox()
            spin.setRange(0, 9999999)
            spin.setMinimumWidth(90)
            spin.setStyleSheet("font-size: 13px;")
            spin.valueChanged.connect(self._mark_op_dirty)
            self.calc_inputs_layout.addWidget(lbl, row_idx * 2, col_idx * 2)
            self.calc_inputs_layout.addWidget(spin, row_idx * 2, col_idx * 2 + 1)
            self.calc_inputs.append(lbl)
            self.calc_inputs.append(spin)

    def _calculate(self):
        # Gera codigo URM para a expressao e carrega no editor (sem executar)
        expr_text = self.calc_expr.text().strip()
        if expr_text:
            self._generate_expression_code(expr_text)

    def _generate_expression_code(self, expr: str):
        # Avalia a expressao passo a passo e mostra o codigo URM gerado no log
        self._log(f"═════════ EXPRESSÃO: {expr} ═════════")
        logs = []
        try:
            result = ExpressionEvaluator.evaluate(expr, self.machine, log_func=lambda msg: logs.append(msg))
        except Exception as e:
            self._log(f"ERRO na expressao: {e}")
            self.statusBar().showMessage(f"   ERRO: {e}")
            return

        for msg in logs:
            self._log(msg)

        self.calc_result.setText(str(result))
        self._log(f"--- RESULTADO: {expr} = {result}")
        self.statusBar().showMessage(f"   Resultado: {result}")

        # Carrega o ultimo programa gerado no editor e na maquina
        prog = getattr(self.machine, '_last_urm_program', None)
        if prog:
            self.editor.setPlainText(prog.strip())
            self.machine.load_program(prog)

        # Define registos iniciais a partir do estado usado na ultima operacao
        init_regs = getattr(self.machine, '_last_initial_registers', {})
        if init_regs:
            self.machine.set_initial_registers(init_regs)

        # Actualiza painel de registos conforme o programa
        self._replace_register_frames()

        # Mostra os registos com os valores iniciais correctos
        max_reg = self._get_program_max_register()
        for i in range(1, max_reg + 1):
            if i in self.reg_cells:
                self.reg_cells[i].set_value(init_regs.get(i, 0), "idle")

    def _generate_from_operation(self):
        # Gera e executa programa URM para operacao e valores configurados
        op = self.calc_op.currentText()
        n = self.calc_n.value()
        spins = [self.calc_inputs[i] for i in range(1, len(self.calc_inputs), 2)]
        if len(spins) < n:
            return

        values = [s.value() for s in spins[:n]]

        program = URMGenerator.generate(op, n)
        if not program:
            self._log("ERRO: Nao foi possivel gerar o programa.")
            return

        self.editor.setPlainText(program.strip())
        self.statusBar().showMessage(f"   Operacao: {n} valor(es) para '{op}'")

        ok = self.machine.load_program(program)
        if not ok:
            self._log(f"ERRO ao carregar programa: {self.machine.error}")
            return

        # Actualiza o painel de registos conforme o programa gerado
        self._replace_register_frames()

        init_regs = {}
        reg_map = {
            "+": lambda i: i + 2,
            "×": lambda i: i + 2,
            "-": lambda i: i + 1,
            "÷": lambda i: i + 1,
            "^": lambda i: i + 2,
            "!": lambda i: 1,
            "fibonacci": lambda i: 1,
            "raiz": lambda i: 1,
            "máximo": lambda i: i + 1,
            "mdc": lambda i: i + 1,
            "igual": lambda i: i + 1,
            "menor": lambda i: i + 1,
            "primo": lambda i: 1,
            "quad": lambda i: 1,
            "par": lambda i: 1,
            "media": lambda i: i + 1,
            "soma3": lambda i: i + 1,
        }
        mapper = reg_map.get(op, lambda i: i + 2)
        for i, val in enumerate(values):
            init_regs[mapper(i)] = val

        self.machine.set_initial_registers(init_regs)

        # Sincroniza os cards visuais de registos com os valores gerados.
        # Sem isto, btn_run/btn_step (via _load_current_program) leem os
        # cards ainda a 0 e sobrescrevem os registos corretos da máquina.
        max_reg = self._get_program_max_register()
        for i in range(1, max_reg + 1):
            if i in self.reg_cells:
                self.reg_cells[i].set_value(init_regs.get(i, 0), "idle")

        self._update_ui()
        self._refresh_program_table()

        regs_info = ", ".join(f"R{k}={v}" for k, v in sorted(init_regs.items()))
        self._log(f"--- Programa gerado para: {values}  {op}")
        self._log(f"--- Registos iniciais: {regs_info}")
        self._log("--- Prima 'Executar' ou 'Passo a Passo' para executar.")
        self.statusBar().showMessage(f"   Programa URM gerado para '{op}' — prima Executar")
        self.lbl_stat_tip.setText(f"● Programa carregado — prima Executar")
        self._op_dirty = False

    def _style_header(self):
        # Aplica estilo ao cabecalho, badge e labels laterais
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
        # Aplica estilo tematico aos botoes de insercao (Z, S, T, J)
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

    def _style_log(self):
        # Aplica estilo destacado ao painel de logs
        self.log_text.setStyleSheet(f"""
            background-color: #0a0e14;
            color: #e5e7eb;
            border: 2px solid {C['blue']}55;
            border-radius: 6px;
            padding: 8px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 12px;
            selection-background-color: {C['blue']}55;
        """)
        self.lbl_log_title.setStyleSheet(
            f"color: {C['blue']}; font-size: 11px;"
            f"font-weight: bold; letter-spacing: 1px;"
        )

    def _style_labels(self):
        # Aplica estilo global a todas as labels da interface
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
        # Preenche o painel de referencia rapida com HTML formatado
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
