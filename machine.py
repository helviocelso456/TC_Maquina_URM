import re


# Simulador da Maquina de Registo Ilimitado (URM)
class URMMachine:

    def __init__(self):
        # Inicializa a maquina no estado resetado
        self.reset()

    def reset(self):
        # Reinicia todos os estados da maquina para os valores padrao
        self.instructions = []  # Lista de instrucoes parseadas
        self.raw_lines = []     # Linhas de codigo originais (para mostrar na UI)
        self.registers = {}     # Dicionario de registos: indice -> valor
        self.pc = 1             # Program Counter (ponteiro de instrucao)
        self.step_count = 0     # Contador de passos executados
        self.halted = False     # Flag de terminacao
        self.error = None       # Mensagem de erro, se houver

    def load_program(self, text: str):
        # Carrega um programa a partir de uma string de texto
        self.reset()
        self.raw_lines = text.splitlines()
        for line in self.raw_lines:
            line = line.strip()
            # Remove comentarios (// ou #)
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
        # Converte uma linha de texto numa tupla (opcode, args) estruturada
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
        # Le o valor de um registo (devolve 0 se nunca foi definido)
        return self.registers.get(idx, 0)

    def _set_reg(self, idx: int, val: int):
        # Define o valor de um registo
        self.registers[idx] = val

    def set_initial_registers(self, values: dict):
        # Define valores iniciais para registos especificos
        for k, v in values.items():
            self.registers[k] = v

    def step(self) -> dict:
        # Executa uma instrucao e devolve informacao detalhada sobre o estado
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

        # Se PC saiu do intervalo valido, o programa termina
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

    def run_until_halt(self, max_steps=100):
        # Executa o programa ate terminar ou atingir o limite de passos
        results = []
        while not self.halted and self.error is None and self.step_count < max_steps:
            r = self.step()
            if r:
                results.append(r)
        if self.step_count >= max_steps:
            self.error = "Limite maximo de passos atingido."
        return results

    def get_registers_snapshot(self) -> dict:
        # Devolve uma copia do estado actual de todos os registos
        return dict(self.registers)

    def get_current_instruction_text(self) -> str:
        # Devolve o texto da instrucao actual para mostrar na UI
        if not self.instructions or self.halted:
            return "—"
        idx = self.pc - 1
        if 0 <= idx < len(self.raw_lines):
            return self.raw_lines[idx].strip()
        return "—"
