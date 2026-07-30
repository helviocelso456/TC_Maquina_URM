# Gerador automatico de programas URM para operacoes aritmeticas
class URMGenerator:

    @staticmethod
    def generate_sum(n: int) -> str:
        # Gera codigo URM para somar n valores (R2 a R{n+1}), resultado em R1
        if n <= 0:
            return ""
        if n == 1:
            return "T(2,1)    // R1 = R2 (unico operando)"

        tmp = n + 2
        lines = [f"T(2,1)    // R1 = R2 (primeiro operando)"]

        for reg in range(3, n + 2):
            lines.append(f"Z({tmp})    // R{tmp} = 0 (contador)")
            loop = len(lines) + 1
            end = loop + 4
            lines.append(f"J({tmp},{reg},{end}) // se R{tmp}=R{reg}, fim do loop")
            lines.append(f"S(1)              // R1++")
            lines.append(f"S({tmp})            // R{tmp}++")
            lines.append(f"J(1,1,{loop})  // volta ao inicio do loop")

        return "\n".join(lines)

    @staticmethod
    def _add_mul_block(lines, op1_src, op2_src):
        # Adiciona bloco de multiplicacao de dois operandos (soma repetida)
        OUTER = 10  # Registo contador externo
        INNER = 11  # Registo contador interno

        lines.append("Z(1)   // R1 = 0 (resultado)")
        lines.append(f"Z({OUTER})   // R{OUTER}=0 (contador externo)")
        j1 = len(lines) + 1
        lines.append(f"J({OUTER},{op2_src},{j1+8}) // se R{OUTER}==R{op2_src}, fim")
        lines.append(f"Z({INNER})   // R{INNER}=0 (contador interno)")
        j2 = len(lines) + 1
        lines.append(f"J({INNER},{op1_src},{j2+4}) // se R{INNER}==R{op1_src}, prox")
        lines.append("S(1)   // R1++")
        lines.append(f"S({INNER})   // R{INNER}++")
        lines.append(f"J({INNER},{INNER},{j2}) // loop interno (volta ao check)")
        lines.append(f"S({OUTER})   // R{OUTER}++")
        lines.append(f"J({OUTER},{OUTER},{j1}) // loop externo (volta ao check)")

    @staticmethod
    def generate_mul(n: int) -> str:
        # Gera codigo URM para multiplicar n valores
        if n <= 0:
            return ""
        if n == 1:
            return "T(2,1)    // R1 = R2 (unico operando)"

        lines = []
        URMGenerator._add_mul_block(lines, 2, 3)

        for reg in range(4, n + 2):
            save1 = 12 + 2 * (reg - 4)
            save2 = save1 + 1
            lines.append(f"T(1,{save1})   // salva R1 -> R{save1}")
            lines.append(f"T({reg},{save2})   // salva R{reg} -> R{save2}")
            URMGenerator._add_mul_block(lines, save1, save2)

        return "\n".join(lines)

    @staticmethod
    def generate_power() -> str:
        # Gera codigo URM para potenciacao R1 = R2 ^ R3
        return """// R1 = R2 ^ R3 (R2 elevado a R3)
Z(1)
S(1)
Z(4)
J(4,3,18)
Z(6)
Z(7)
J(7,2,15)
Z(8)
J(8,1,13)
S(6)
S(8)
J(8,8,9)
S(7)
J(7,7,7)
T(6,1)
S(4)
J(4,4,4)"""

    @staticmethod
    def generate_fact() -> str:
        # Gera codigo URM para factorial R1 = R2!
        return """// f(x) = x!  —  R2 como entrada, resultado em R1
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
T(3,1)"""

    @staticmethod
    def generate_sub() -> str:
        # Gera codigo URM para subtraccao truncada R1 = max(R1 - R2, 0)
        return """// monus(x,y) = max(x-y, 0)  —  R1 = R1 - R2 (truncado)
Z(3)
T(2,4)
J(4,1,8)
J(3,1,10)
S(3)
S(4)
J(1,1,3)
T(3,1)
J(1,1,11)
Z(1)"""

    @staticmethod
    def generate_div() -> str:
        # Gera codigo URM para divisao inteira R1 = R1 / R2
        return """// R1 = R1 / R2 (divisao inteira)
// Algoritmo: subtraccao repetida por "corrida" de contadores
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
T(3,1)"""

    @staticmethod
    def generate(operation: str, n: int) -> str:
        # Ponto de entrada: gera programa URM para a operacao e numero de operandos
        op_map = {
            "+": URMGenerator.generate_sum,
            "×": URMGenerator.generate_mul,
        }
        static_map = {
            "-": URMGenerator.generate_sub,
            "÷": URMGenerator.generate_div,
            "^": URMGenerator.generate_power,
            "!": URMGenerator.generate_fact,
        }
        if operation in op_map:
            return op_map[operation](n)
        if operation in static_map:
            return static_map[operation]()
        return ""

    @staticmethod
    def get_static_ops() -> tuple:
        # Devolve operacoes com numero fixo de operandos
        return ("-", "÷", "^", "!")

    @staticmethod
    def get_dynamic_ops() -> tuple:
        # Devolve operacoes com numero variavel de operandos
        return ("+", "×")
