"""網羅率の検査の試験に使う。safe_div の b == 0 の枝を、試験が通らない。"""


def add(a: int, b: int) -> int:
    return a + b


def safe_div(a: float, b: float) -> float:
    if b == 0:
        return 0.0
    return a / b
