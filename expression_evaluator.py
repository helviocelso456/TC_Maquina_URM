import re
from program_generator import URMGenerator


# ============================================================================
# AVALIADOR DE EXPRESSOES ARITMETICAS
#
# CONCEITO CENTRAL — "a maquina e o meio, nao o fim":
#   Em vez de calcular a expressao directamente com o Python, este modulo gera
#   e executa UM programa URM para CADA operacao binaria (ou fatorial) que
#   aparece na expressao. O resultado intermédio de cada sub-operacao e depois
#   combinado na avaliacao geral. Ou seja, a expressao "2+3×4" e avaliada
#   executando programas URM reais para o "3×4" e depois para o "2+12".
#
# FLUXO DE AVALIACAO (3 passos):
#   1. tokenize -> converte a string numa lista de tokens (numeros e operadores)
#   2. validate -> verifica se a expressao esta sintaticamente correcta
#   3. to_rpn   -> reordena os tokens para RPN usando o algoritmo
#                  Shunting-yard (as operacoes ficam na ordem de execucao)
#   Depois, percorre a RPN com uma PILHA: numeros sao empurrados; operadores
#   retiram operandos da pilha, geram/executam o programa URM e empurram o
#   resultado de volta.
#
# ESTRUTURA DE DADOS usada na avaliacao:
#   * stack (lista Python) -> pilha de operandos/resultados intermédios; o topo
#     e o ultimo elemento (pop remove o mais recente).
# ============================================================================

# Avaliador de expressoes aritmeticas que gera codigo URM para cada operacao
class ExpressionEvaluator:

    # Precedencia dos operadores (maior = avalia primeiro)
    PRECEDENCE = {'+': 1, '-': 1, '×': 2, '/': 2, '^': 3}
    # Associatividade esquerda (True) ou direita (False)
    #   * Esquerda:  2-3-4 = (2-3)-4   -> desempata-se movendo o operador da pilha
    #   * Direita:   2^3^4 = 2^(3^4)   -> mantem-se o operador na pilha
    LEFT_ASSOC = {'+': True, '-': True, '×': True, '/': True, '^': False}

    @staticmethod
    def tokenize(expr: str):
        # CONCEITO: tokenizacao (analise lexica).
        # Parte a expressao em unidades minimas ("tokens") reconheciveis:
        # numeros inteiros (\d+) ou um caracter de operador. O '*' e convertido
        # em '×' para uniformizar com os geradores de programas.
        expr = expr.replace('*', '×')
        pattern = r'\d+|[+\-×/^()!]'
        return re.findall(pattern, expr)

    @staticmethod
    def validate(expr: str):
        # CONCEITO: validacao sintactica (analise da estrutura da expressao).
        # Verifica, por camadas:
        #   1. caracteres permitidos (numeros e operadores validos);
        #   2. parenteses balanceados (contador parens sobe/desce);
        #   3. ordem dos tokens com uma MAQUINA DE ESTADOS de 2 estados:
        #      expect_number (True -> espera-se numero/'(' ) e o inverso.
        #      Em cada posicao so sao aceites certos tokens; qualquer token
        #      "fora de lugar" (ex: operador apos operador) e rejeitado.
        if not expr.strip():
            raise ValueError("Expressão vazia")

        invalid = re.findall(r'[^\d+\-×/^()!\s*]', expr)
        if invalid:
            raise ValueError(f"Carácter(es) inválido(s): {', '.join(repr(c) for c in set(invalid))}")

        tokens = ExpressionEvaluator.tokenize(expr)
        if not tokens:
            raise ValueError("Expressão vazia após tokenização")

        parens = 0
        for t in tokens:
            if t == '(':
                parens += 1
            elif t == ')':
                parens -= 1
                if parens < 0:
                    raise ValueError("Parêntese ')' sem correspondente '('")
        if parens > 0:
            raise ValueError(f"Falta {parens} parêntese(s) de fecho ')'")

        expect_number = True
        for t in tokens:
            is_num = re.match(r'\d+', t)
            is_op = t in '+-×/^'
            is_paren_open = t == '('
            is_paren_close = t == ')'
            is_fact = t == '!'

            if expect_number:
                if is_num:
                    expect_number = False
                elif is_paren_open:
                    expect_number = True
                elif is_fact:
                    raise ValueError(f"Fatorial '!' sem número antes")
                elif is_op:
                    raise ValueError(f"Operador '{t}' sem operando esquerdo")
                elif is_paren_close:
                    raise ValueError(f"Parêntese ')' inesperado")
            else:
                if is_op:
                    expect_number = True
                elif is_paren_open:
                    raise ValueError(f"Falta operador antes de '('")
                elif is_paren_close:
                    expect_number = False
                elif is_fact:
                    expect_number = False
                elif is_num:
                    raise ValueError(f"Falta operador entre números")

        if expect_number:
            raise ValueError("Expressão termina com operador sem operando direito")

    @staticmethod
    def to_rpn(tokens):
        # CONCEITO: algoritmo Shunting-yard (Dijkstra).
        # Converte a expressao infixa (ordem normal de leitura) para RPN
        # (notacao polaca inversa), em que os operadores aparecem DEPOIS dos
        # operandos, exactamente na ordem em que devem ser executados.
        # ESTRUTURAS DE DADOS: duas pilhas/lista:
        #   * output -> sequencia RPN final (operandos e operadores por ordem)
        #   * ops    -> pilha de operadores/parênteses a aguardar saida
        # Regra: so se desempilha um operador quando o novo tem MENOR (ou
        # igual, se associativo a esquerda) precedencia, respeitando parenteses.
        output = []
        ops = []
        for token in tokens:
            if re.match(r'\d+', token):
                output.append(int(token))
            elif token == '(':
                ops.append(token)
            elif token == ')':
                while ops and ops[-1] != '(':
                    output.append(ops.pop())
                if ops and ops[-1] == '(':
                    ops.pop()
            else:
                while (ops and ops[-1] != '(' and
                       (ExpressionEvaluator.PRECEDENCE.get(ops[-1], 0) >
                        ExpressionEvaluator.PRECEDENCE.get(token, 0) or
                        (ExpressionEvaluator.PRECEDENCE.get(ops[-1], 0) ==
                         ExpressionEvaluator.PRECEDENCE.get(token, 0) and
                         ExpressionEvaluator.LEFT_ASSOC.get(token, True)))):
                    output.append(ops.pop())
                ops.append(token)
        while ops:
            output.append(ops.pop())
        return output

    @staticmethod
    def _generate_and_run(machine, op_log, a: int, op: str, b: int) -> int:
        # CONCEITO: cada operacao binaria e resolvida por um programa URM.
        # Passos:
        #   1. gera o programa URM adequado (somador, multiplicador, ...);
        #   2. carrega-o na maquina e define os registos iniciais com os
        #      operandos (reg_map associa a operacao aos registos correctos);
        #   3. executa ate parar e le o resultado em R1 (convencao URM);
        #   4. guarda o programa/registos para a interface (ultimo run) e
        #      faz reset para a maquina ficar pronta para a proxima operacao.
        # Nota: a subtracção/divisao usam R1 e R2 como operandos, as restantes
        # usam R2 e R3 — daí a tabela reg_map.
        n = 2
        program = URMGenerator.generate(op, n)
        if not program:
            return 0

        op_log(f"Programa URM gerado para {a} {op} {b}:")
        for line in program.splitlines():
            op_log(f"  {line}")

        ok = machine.load_program(program)
        if not ok:
            return 0

        reg_map = {
            "+": {0: 2, 1: 3},
            "×": {0: 2, 1: 3},
            "-": {0: 1, 1: 2},
            "/": {0: 1, 1: 2},
            "^": {0: 2, 1: 3},
        }
        mapping = reg_map.get(op, {0: 2, 1: 3})
        init_regs = {mapping[0]: a, mapping[1]: b}
        op_log(f"  Registos iniciais: R{mapping[0]}={a}, R{mapping[1]}={b}")
        machine.set_initial_registers(init_regs)

        machine.run_until_halt(100000)
        if machine.error:
            return 0

        result = machine.registers.get(1, 0)
        op_log(f"  Passos executados: {machine.step_count}")
        op_log(f"  Resultado intermédio: {result}")
        # Guarda o ultimo programa, registos (final) e registos iniciais antes de resetar
        machine._last_urm_program = program
        machine._last_registers = dict(machine.registers)
        machine._last_initial_registers = dict(init_regs)
        machine.reset()
        return result

    @staticmethod
    def _generate_and_run_factorial(machine, op_log, a: int) -> int:
        # CONCEITO: variante do _generate_and_run para o fatorial (operacao
        # UNARIA): so recebe um operando, colocado em R1 (entrada do gerador).
        program = URMGenerator.generate("!", 1)
        if not program:
            return 0

        op_log(f"Programa URM gerado para {a} !:")
        for line in program.splitlines():
            op_log(f"  {line}")

        ok = machine.load_program(program)
        if not ok:
            return 0

        init_regs = {1: a}
        op_log(f"  Registo inicial: R1={a} (entrada)")
        machine.set_initial_registers(init_regs)

        machine.run_until_halt(100000)
        if machine.error:
            return 0

        result = machine.registers.get(1, 0)
        op_log(f"  Passos executados: {machine.step_count}")
        op_log(f"  Resultado intermédio: {result}")
        # Guarda o ultimo programa, registos (final) e registos iniciais antes de resetar
        machine._last_urm_program = program
        machine._last_registers = dict(machine.registers)
        machine._last_initial_registers = {1: a}
        machine.reset()
        return result

    @staticmethod
    def evaluate(expr: str, machine, log_func=print):
        # CONCEITO: avaliador orientado a RPN com execucao URM por sub-operacao.
        # Percorre a sequencia RPN usando uma PILHA:
        #   * numero -> PUSH para a pilha;
        #   * '!'    -> POP de 1 operando, executa o programa fatorial,
        #               PUSH do resultado;
        #   * operador binario -> POP de 2 operandos (b=topo, a=seguinte),
        #               executa o programa URM correspondente, PUSH do resultado.
        # No fim, o topo da pilha e o RESULTADO FINAL da expressao.
        log_func(f"Expressão original: {expr}")

        ExpressionEvaluator.validate(expr)

        tokens = ExpressionEvaluator.tokenize(expr)
        log_func(f"Tokens: {tokens}")

        rpn = ExpressionEvaluator.to_rpn(tokens)
        rpn_str = ' '.join(str(t) for t in rpn)
        log_func(f"RPN (ordem de execução): {rpn_str}")
        log_func("---")

        stack = []
        step = 0

        for token in rpn:
            if isinstance(token, int):
                stack.append(token)
                log_func(f"PUSH({token})  → pilha: {stack}")
            elif token == '!':
                a = stack.pop()
                step += 1
                log_func(f"")
                log_func(f"Passo {step}: {a}!")
                op_logger = lambda msg, step=step: log_func(f"  {msg}")
                result = ExpressionEvaluator._generate_and_run_factorial(machine, op_logger, a)
                stack.append(result)
                log_func(f"Resultado → pilha: {stack}")
                log_func(f"{'-'*40}")
            else:
                b = stack.pop()
                a = stack.pop()
                step += 1
                log_func(f"")
                log_func(f"Passo {step}: {a} {token} {b}")
                op_logger = lambda msg, step=step: log_func(f"  {msg}")
                result = ExpressionEvaluator._generate_and_run(machine, op_logger, a, token, b)
                stack.append(result)
                log_func(f"Resultado → pilha: {stack}")
                log_func(f"{'-'*40}")

        final = stack[0] if stack else 0
        log_func(f"")
        log_func(f"RESULTADO FINAL: {expr} = {final}")
        return final
