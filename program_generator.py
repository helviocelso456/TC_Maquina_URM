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
    def generate_fib() -> str:
        # Gera codigo URM para fibonacci: R1 = fib(R1)
        return """// fib(x) — R1 como entrada e saida
S(3)
J(4,1,18)
Z(5)
Z(6)
J(6,2,9)
S(5)
S(6)
J(1,1,5)
Z(6)
J(6,3,14)
S(5)
S(6)
J(1,1,10)
T(3,2)
T(5,3)
S(4)
J(1,1,2)
T(2,1)"""

    @staticmethod
    def generate_sqrt() -> str:
        # Gera codigo URM para raiz quadrada inteira: R1 = floor(sqrt(R1))
        return """// raiz_quadrada(x) = floor(sqrt(x)) — R1 entrada e saida
Z(3)
Z(4)
S(5)
T(4,6)
Z(7)
J(7,5,10)
S(6)
S(7)
J(1,1,6)
Z(7)
J(7,6,15)
J(7,1,20)
S(7)
J(1,1,11)
T(6,4)
S(3)
S(5)
S(5)
J(1,1,4)
T(3,1)"""

    @staticmethod
    def generate_max() -> str:
        # Gera codigo URM para maximo: R1 = max(R1, R2)
        return """// max(x,y) — R1 = max(R1, R2)
T(1,4)
T(2,5)
J(4,2,8)
J(5,1,10)
S(4)
S(5)
J(1,1,3)
T(2,1)
J(1,1,10)"""

    @staticmethod
    def generate_gcd() -> str:
        # Gera codigo URM para MDC (Algoritmo de Euclides): R1 = mdc(R1, R2)
        return """// mdc(x,y) — Algoritmo de Euclides
J(1,2,12)
J(1,2,5)
Z(3)
T(2,4)
T(1,2)
T(4,1)
J(1,1,1)
Z(3)
T(1,4)
T(2,1)
T(4,2)
J(1,1,1)
T(1,3)"""

    @staticmethod
    def generate_eq() -> str:
        # Gera codigo URM para igualdade: R1 = 1 se R1 == R2, 0 caso contrario
        return """// igual(x,y) — R1 = 1 se x==y, 0 caso contrario
Z(3)
J(1,2,5)
J(3,3,7)
S(3)
J(1,1,1)"""

    @staticmethod
    def generate_lt() -> str:
        # Gera codigo URM para menor que: R1 = 1 se R1 < R2, 0 caso contrario
        return """// menor(x,y) — R1 = 1 se x<y, 0 caso contrario
Z(3)
T(2,4)
Z(5)
J(4,5,9)
S(3)
S(5)
J(1,1,5)
Z(3)
S(3)
J(3,4,11)
Z(3)
J(1,1,1)"""

    @staticmethod
    def generate_prime() -> str:
        # Gera codigo URM para primalidade: R1 = 1 se primo, 0 caso contrario
        return """// primo(x) — R1 = 1 se primo, 0 caso contrario
Z(3)
J(1,3,18)
J(1,3,18)
Z(4)
S(4)
Z(5)
S(5)
J(5,1,16)
Z(6)
Z(7)
J(7,4,14)
Z(8)
J(8,5,12)
S(6)
S(8)
J(1,1,8)
J(6,1,16)
S(7)
J(1,1,7)
S(5)
J(1,1,6)
S(3)
J(1,1,1)"""

    @staticmethod
    def generate_square() -> str:
        # Gera codigo URM para quadrado: R1 = R1^2
        return """// quadrado(x) = x^2 — R1 entrada e saida
Z(3)
Z(4)
J(3,1,12)
T(1,5)
Z(6)
J(5,6,10)
S(4)
S(6)
J(1,1,6)
S(3)
J(1,1,3)
T(4,1)"""

    @staticmethod
    def generate_parity() -> str:
        # Gera codigo URM para par/impar: R1 = 0 se par, 1 se impar
        return """// par_impar(x) — R1 = 0 se par, 1 se impar
Z(4)
J(4,1,8)
S(5)
J(5,1,10)
S(4)
S(4)
J(1,1,2)
Z(1)
J(1,1,12)
Z(1)
S(1)"""

    @staticmethod
    def generate_media() -> str:
        # Gera codigo URM para media inteira: R1 = floor((R1 + R2) / 2)
        return """// media(x,y) = floor((x+y)/2) — R1, R2 entrada, R1 saida
Z(3)
J(3,2,6)
S(1)
S(3)
J(1,1,2)
Z(2)
S(2)
S(2)
Z(3)
Z(5)
J(5,2,15)
J(5,1,27)
S(5)
J(1,1,11)
Z(5)
T(2,6)
J(6,1,22)
J(5,1,25)
S(5)
S(6)
J(1,1,17)
T(5,1)
S(3)
J(1,1,10)
Z(1)
J(1,1,23)
T(3,1)"""

    @staticmethod
    def generate_soma3() -> str:
        # Gera codigo URM para soma de 3 valores: R1 = R1 + R2 + R3
        return """// soma3(x,y,z) = x + y + z — R1, R2, R3 entrada, R1 saida
Z(4)
J(4,2,6)
S(1)
S(4)
J(1,1,2)
Z(4)
J(4,3,11)
S(1)
S(4)
J(1,1,7)"""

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
            "fibonacci": URMGenerator.generate_fib,
            "raiz": URMGenerator.generate_sqrt,
            "máximo": URMGenerator.generate_max,
            "mdc": URMGenerator.generate_gcd,
            "igual": URMGenerator.generate_eq,
            "menor": URMGenerator.generate_lt,
            "primo": URMGenerator.generate_prime,
            "quad": URMGenerator.generate_square,
            "par": URMGenerator.generate_parity,
            "media": URMGenerator.generate_media,
            "soma3": URMGenerator.generate_soma3,
        }
        if operation in op_map:
            return op_map[operation](n)
        if operation in static_map:
            return static_map[operation]()
        return ""

    @staticmethod
    def get_static_ops() -> tuple:
        # Devolve operacoes com numero fixo de operandos
        return ("-", "÷", "^", "!", "fibonacci", "raiz", "máximo", "mdc", "igual", "menor", "primo", "quad", "par", "media", "soma3")

    @staticmethod
    def get_dynamic_ops() -> tuple:
        # Devolve operacoes com numero variavel de operandos
        return ("+", "×")
