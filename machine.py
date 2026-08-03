import re


# ============================================================================
# MODELO TEORICO — MAQUINA DE REGISTO ILIMITADO (URM)
#
# Uma URM (Unlimited Register Machine) e o modelo de computacao usado para
# definir o que significa "computavel". A maquina possui:
#
#   * Um conjunto ILIMITADO de registos R1, R2, R3, ... (na pratica o codigo
#     usa um dicionario esparso: so os registos realmente usados existem).
#   * Cada registo guarda um NUMERO NATURAL (0, 1, 2, ...) — nunca negativos.
#   * Apenas 4 tipos de instrucoes, executadas sequencialmente:
#
#        Z(n)          Rn := 0                          (Zerar)
#        S(n)          Rn := Rn + 1                     (Sucessor)
#        T(m, n)       Rn := Rm                         (Transferencia/Copia)
#        J(m, n, q)    se Rm == Rn entao PC := q        (Salto condicional)
#
#   * Um apontador de programa (PC) que indica qual instrucao executar.
#   * O programa TERMINA quando o PC sai do intervalo 1..N (executa a
#     instrucao seguinte a ultima), isto e, "cai" fora do programa.
#
# O modelo e "ilimitado" porque nunca ha limite no numero de registos nem no
# tamanho dos valores, o que o torna equivalente em poder computacional as
# maquinas de Turing.
# ============================================================================

# Simulador da Maquina de Registo Ilimitado (URM)
class URMMachine:

    def __init__(self):
        # Inicializa a maquina no estado resetado (todos os registos a 0)
        self.reset()

    def reset(self):
        # Reinicia todos os estados da maquina para os valores padrao.
        # ESTADOS (estruturas de dados internas da maquina):
        self.instructions = []  # Lista do programa PARSEADO: cada elemento e
                                # uma tupla ('Z', (n,)) | ('T', (m, n)) | ('J', (m, n, q))
        self.raw_lines = []     # Linhas de codigo originais (texto bruto),
                                # guardadas separadamente para mostrar na UI
        self.registers = {}     # DICIONARIO ESPARSO de registos: {indice: valor}.
                                # Um registo ausente equivale a 0 (e convencao
                                # matematica da URM que todo o registo comeca em 0).
        self.pc = 1             # Program Counter: numero da instrucao actual
                                # (1-based — a instrucao I1 e a primeira linha)
        self.step_count = 0     # Contador de passos executados (para estatisticas)
        self.halted = False     # Flag de terminacao: True quando o PC sai do programa
        self.error = None       # Mensagem de erro, ou None se correu bem

    def load_program(self, text: str):
        # Carrega um programa a partir de uma string de texto.
        # Passos: (1) reinicia a maquina; (2) separa o texto em linhas;
        # (3) remove comentarios; (4) converte cada linha numa instrucao
        # estruturada. Se alguma linha nao for reconhecida, aborta com erro.
        self.reset()
        self.raw_lines = text.splitlines()
        for line in self.raw_lines:
            line = line.strip()
            # Remove comentarios (// ou #) — tudo a partir do marcador e ignorado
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
        # Um programa vazio "termina" imediatamente
        self.halted = len(self.instructions) == 0
        return True

    def _parse_instruction(self, line: str):
        # Converte uma linha de texto numa tupla (opcode, args) estruturada.
        # Exemplos:
        #   "S(1)"        -> ('S', (1,))
        #   "T(2,1)"      -> ('T', (2, 1))
        #   "J(4,3,7)"    -> ('J', (4, 3, 7))   (7 e a LINHA de destino do salto)
        m = re.match(r'^\s*([ZSTJ])\s*\(\s*(\d+)\s*(?:,\s*(\d+)\s*(?:,\s*(\d+)\s*)?)?\)\s*$', line, re.IGNORECASE)
        if not m:
            return None
        op = m.group(1).upper()
        a1 = int(m.group(2))
        a2 = int(m.group(3)) if m.group(3) else None
        a3 = int(m.group(4)) if m.group(4) else None
        # Valida a aridade (numero de argumentos) de cada instrucao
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
        # Le o valor de um registo. Se nunca foi definido, devolve 0
        # (convencao da URM: todos os registos comecam com valor 0).
        return self.registers.get(idx, 0)

    def _set_reg(self, idx: int, val: int):
        # Define o valor de um registo (cria a entrada no dicionario se preciso)
        self.registers[idx] = val

    def set_initial_registers(self, values: dict):
        # Define valores iniciais para registos especificos — e aqui que
        # os "argumentos de entrada" do programa sao carregados.
        # Ex: {2: 5, 3: 7} coloca R2=5 e R3=7 antes da execucao.
        for k, v in values.items():
            self.registers[k] = v

    def step(self) -> dict:
        # Ciclo buscar-descodificar-executar: executa UMA instrucao e devolve
        # informacao detalhada sobre o que aconteceu (para a UI animar a execucao).
        if self.halted or self.error:
            return None

        # Se o PC aponta para fora do programa, a maquina termina
        if self.pc < 1 or self.pc > len(self.instructions):
            self.halted = True
            return None

        # Busca a instrucao na posicao pc-1 (o PC e 1-based, a lista e 0-based)
        op, args = self.instructions[self.pc - 1]
        old_regs = dict(self.registers)  # snapshot antes do passo (para a UI)

        self.step_count += 1
        changed_reg = None
        jump_taken = False
        description = ""

        # ---------- Z(n) : Rn := 0 ----------
        if op == 'Z':
            n = args[0]
            self._set_reg(n, 0)
            changed_reg = n
            description = f"Z({n})  —  R{n} = 0"
            self.pc += 1  # avanca para a proxima instrucao

        # ---------- S(n) : Rn := Rn + 1 ----------
        elif op == 'S':
            n = args[0]
            self._set_reg(n, self._get_reg(n) + 1)
            changed_reg = n
            description = f"S({n})  —  R{n} += 1  (agora {self._get_reg(n)})"
            self.pc += 1

        # ---------- T(m, n) : Rn := Rm (copia) ----------
        elif op == 'T':
            m, n = args
            self._set_reg(n, self._get_reg(m))
            changed_reg = n
            description = f"T({m},{n})  —  R{n} = R{m} = {self._get_reg(n)}"
            self.pc += 1

        # ---------- J(m, n, q) : se Rm == Rn, salta para a linha q ----------
        # Nota conceitual: o terceiro argumento NAO e um registo — e o numero
        # da linha de destino (PC := q). E o unico mecanismo de controlo de
        # fluxo (permite construir loops e condicionais na URM).
        elif op == 'J':
            m, n, q = args
            if self._get_reg(m) == self._get_reg(n):
                self.pc = q
                jump_taken = True
                description = f"J({m},{n},{q})  —  R{m}=R{n}, salta para I{q}"
            else:
                self.pc += 1
                description = f"J({m},{n},{q})  —  R{m}!=R{n}, continua"

        # CRITERIO DE TERMINACAO: se o PC saiu do intervalo valido, o programa
        # "caiu" para fora da ultima instrucao e a maquina para.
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
        # Executa o programa ate terminar ou atingir o limite de passos.
        # O limite max_steps e uma salvaguarda pratica para evitar loops
        # infinitos (um programa URM pode, em teoria, nunca terminar).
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
