# Fabrica de instrucoes URM — gera strings no formato correto
class URMFunctions:

    @staticmethod
    def Z(n: int = 1) -> str:
        # Zero: define o registo Rn para 0
        return f"Z({n})"

    @staticmethod
    def S(n: int = 1) -> str:
        # Sucessor: incrementa o registo Rn em 1
        return f"S({n})"

    @staticmethod
    def T(m: int = 1, n: int = 2) -> str:
        # Transferencia: copia o valor de Rm para Rn
        return f"T({m},{n})"

    @staticmethod
    def J(m: int = 1, n: int = 2, q: int = 3) -> str:
        # Salto condicional: se Rm == Rn, salta para a instrucao q
        return f"J({m},{n},{q})"
