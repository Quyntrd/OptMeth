# Выполнение методов для варианта 24: f(x) = arcsin(x) на отрезке [0.8, 1.0]
# Точность по задаче возьму Δ = 1e-5 (абсолютная точность по длине интервала).
# Реализованы полностью функции: dichotomy_method, golden_section_method, fibonacci_method.
# Каждая функция возвращает: итоговый отрезок [a,b], приближённое x_min (середина отрезка),
# значение функции в x_min, количество вычислений f, и историю итераций (при необходимости).
# Код написан полностью, все вспомогательные функции реализованы.

import math
from typing import List, Dict


def f(x: float) -> float:
    """Целевая функция: arcsin(x). Определена на [-1, 1]."""
    return math.asin(x)

def dichotomy_method(a: float, b: float, delta: float, eps: float=1e-6) -> Dict:
    """
    Метод дихотомии (бинарный с раздвоением внутри):
    - delta: требуемая точность по длине интервала (останавливаемся, когда b-a < delta)
    - eps: внутренний сдвиг между двумя точками (x1 = mid - eps, x2 = mid + eps)
    Возвращает словарь с результатами и числом вычислений функции.
    """
    evals = 0
    history = []
    while (b - a) > delta:
        mid = (a + b) / 2.0
        x1 = mid - eps / 2.0
        x2 = mid + eps / 2.0
        # Защита от выхода за пределы при очень малом интервале
        if x1 < a: x1 = a
        if x2 > b: x2 = b
        f1 = f(x1); evals += 1
        f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
        if f1 < f2:
            b = x2
        else:
            a = x1
    x_min = (a + b) / 2.0
    return {"method": "dichotomy", "a": a, "b": b, "x_min": x_min, "f_min": f(x_min),
            "evals": evals, "history": history}

def golden_section_method(a: float, b: float, delta: float) -> Dict:
    """
    Метод золотого сечения.
    - delta: требуемая точность по длине интервала
    Возвращает результат и количество вычислений функции.
    """
    phi = (math.sqrt(5) - 1) / 2.0  # ≈ 0.618...
    evals = 0
    # инициализация двух внутренних точек
    x1 = b - phi * (b - a)
    x2 = a + phi * (b - a)
    f1 = f(x1); evals += 1
    f2 = f(x2); evals += 1
    history = [(a, b, x1, x2, f1, f2)]
    while (b - a) > delta:
        if f1 < f2:
            b = x2
            # сдвигаем: x2 <- x1, x1 = b - phi*(b-a)
            x2 = x1
            f2 = f1
            x1 = b - phi * (b - a)
            f1 = f(x1); evals += 1
        else:
            a = x1
            x1 = x2
            f1 = f2
            x2 = a + phi * (b - a)
            f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
    x_min = (a + b) / 2.0
    return {"method": "golden", "a": a, "b": b, "x_min": x_min, "f_min": f(x_min),
            "evals": evals, "history": history}

def fibonacci_sequence_F(n: int) -> List[int]:
    """
    Возвращает список F, где F[i] = F_i при классических индексах Фибоначчи,
    с F_0 = 0, F_1 = 1, F_2 = 1, ... до F_n.
    """
    if n < 0:
        return []
    F = [0] * (n + 1)
    if n >= 0:
        F[0] = 0
    if n >= 1:
        F[1] = 1
    for i in range(2, n + 1):
        F[i] = F[i-1] + F[i-2]
    return F


def fibonacci_method(a: float, b: float, N: int) -> Dict:
    eps = 1e-12
    if a >= b:
        raise ValueError("Нижняя граница a должна быть меньше верхней b.")
    if N < 2:
        raise ValueError("N должно быть не меньше 2 для метода Фибоначчи.")
    # Построим F_math с индексами 0..N
    F = fibonacci_sequence_F(N)
    evals = 0
    history = []
    k = N
    # начальные точки
    # используем отношения F_{k-2}/F_k и F_{k-1}/F_k
    def Fm(i: int) -> int:
        if i < 0:
            return 0
        return F[i]
    x1 = a + (Fm(k-2) / Fm(k)) * (b - a) if Fm(k) != 0 else a
    x2 = a + (Fm(k-1) / Fm(k)) * (b - a) if Fm(k) != 0 else b
    # защита: гарантируем нахождение в [a,b]
    if x1 < a: x1 = a
    if x1 > b: x1 = b
    if x2 < a: x2 = a
    if x2 > b: x2 = b
    f1 = f(x1); evals += 1
    f2 = f(x2); evals += 1
    history.append((a, b, x1, x2, f1, f2))
    for i in range(1, N-2):
        if f1 < f2:
            b = x2
            x2 = x1
            f2 = f1
            k = k - 1
            x1 = a + (Fm(k-2) / Fm(k)) * (b - a) if Fm(k) != 0 else a
            if x1 < a: x1 = a
            if x1 > b: x1 = b
            f1 = f(x1); evals += 1
        else:
            a = x1
            x1 = x2
            f1 = f2
            k = k - 1
            x2 = a + (Fm(k-1) / Fm(k)) * (b - a) if Fm(k) != 0 else b
            if x2 < a: x2 = a
            if x2 > b: x2 = b
            f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
    if f1 < f2:
        b = x2
        x2 = x1
        f2 = f1
        x1 = x2 - eps
        if x1 < a: x1 = a
        if x1 > b: x1 = b
        f1 = f(x1); evals += 1
    else:
        a = x1
        x1 = x2
        f1 = f2
        x2 = x1 + eps
        if x2 < a: x2 = a
        if x2 > b: x2 = b
        f2 = f(x2); evals += 1
    if f1<f2:
        b = x2
    else:
        a = x1
    x_min = (a + b) / 2.0
    return {
        "method": "fibonacci",
        "a": a,
        "b": b,
        "evals": evals,
        "actual_error": b - a,
        "x_min": x_min,
        "f_min": f(x_min),
        "history": history,
        "F_sequence_used": F
    }
