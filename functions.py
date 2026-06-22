class URMFunctions:

    @staticmethod
    def Z(n: int = 1) -> str:
        return f"Z({n})"

    @staticmethod
    def S(n: int = 1) -> str:
        return f"S({n})"

    @staticmethod
    def T(m: int = 1, n: int = 2) -> str:
        return f"T({m},{n})"

    @staticmethod
    def J(m: int = 1, n: int = 2, q: int = 3) -> str:
        return f"J({m},{n},{q})"
