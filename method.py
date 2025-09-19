# Выполнение методов для варианта 24: f(x) = arcsin(x) на отрезке [0.8, 1.0]
# Точность по задаче возьму Δ = 1e-5 (абсолютная точность по длине интервала).
# Реализованы полностью функции: dichotomy_method, golden_section_method, fibonacci_method.
# Каждая функция возвращает: итоговый отрезок [a,b], приближённое x_min (середина отрезка),
# значение функции в x_min, количество вычислений f, и историю итераций (при необходимости).
# Код написан полностью, все вспомогательные функции реализованы.

import math
from typing import Tuple, List, Dict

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
        x1 = mid - eps
        x2 = mid + eps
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

def fibonacci_sequence_up_to(n: int) -> List[int]:
    """Возвращает список Фибоначчи F0..Fn включительно (F0 = 1, F1 = 1 в контексте метода)."""
    if n <= 0:
        return [1]
    F = [1, 1]
    for i in range(2, n+1):
        F.append(F[-1] + F[-2])
    return F

def fibonacci_method(a: float, b: float, N: int) -> Dict:
    """
    Метод Фибоначчи с заранее заданным числом измерений N.
    Алгоритм использует N измерений в сумме (как требует лабораторная).
    Возвращает итоговый интервал, приближённый минимум и число вычислений (равно N).
    """
    if N < 2:
        raise ValueError("N должно быть >= 2 для метода Фибоначчи")
    # Нужно подготовить F_0 .. F_N
    F = fibonacci_sequence_up_to(N+1)  # чтобы были индексы до N+1
    # В традиционной формулировке F1=F2=1. Мы используем смещение, но важно относительное отношение.
    # Инициализация точек:
    k = N
    x1 = a + (F[k-2] / F[k]) * (b - a)
    x2 = a + (F[k-1] / F[k]) * (b - a)
    f1 = f(x1); evals = 1
    f2 = f(x2); evals += 1
    history = [(a, b, x1, x2, f1, f2)]
    # Выполняем N-2 итераций (последняя итерация обычно даёт финальный отрезок)
    for i in range(1, N-1):
        # i от 1 до N-2 включительно
        if f1 < f2:
            b = x2
            x2 = x1
            f2 = f1
            k = k - 1
            # новый x1
            x1 = a + (F[k-2] / F[k]) * (b - a)
            f1 = f(x1); evals += 1
        else:
            a = x1
            x1 = x2
            f1 = f2
            k = k - 1
            x2 = a + (F[k-1] / F[k]) * (b - a)
            f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
    x_min = (a + b) / 2.0
    return {"method": "fibonacci", "a": a, "b": b, "x_min": x_min, "f_min": f(x_min),
            "evals": evals, "history": history, "F_sequence_used": F[:N+1]}

# Параметры задачи
a0 = 0.8
b0 = 1.0
delta = 1e-5  # требуемая точность по длине отрезка

# Запускаем методы
res_dich = dichotomy_method(a0, b0, delta, eps=1e-7)
res_gold = golden_section_method(a0, b0, delta)
gold_evals = res_gold["evals"]

# Для метода Фибоначчи требуемое число измерений взять равным числу измерений в золотом сечении
N_for_fib = gold_evals
# Но метод Фибоначчи требует N>=2 и корректности соотношения F. Если N_for_fib < 2, выставим N=2
if N_for_fib < 2:
    N_for_fib = 2

res_fib = fibonacci_method(a0, b0, N_for_fib)

# Соберём итоговые данные
results = {
    "dichotomy": {"a": res_dich["a"], "b": res_dich["b"], "x_min": res_dich["x_min"], "f_min": res_dich["f_min"], "evals": res_dich["evals"], "interval_length": res_dich["b"]-res_dich["a"]},
    "golden": {"a": res_gold["a"], "b": res_gold["b"], "x_min": res_gold["x_min"], "f_min": res_gold["f_min"], "evals": res_gold["evals"], "interval_length": res_gold["b"]-res_gold["a"]},
    "fibonacci": {"a": res_fib["a"], "b": res_fib["b"], "x_min": res_fib["x_min"], "f_min": res_fib["f_min"], "evals": res_fib["evals"], "interval_length": res_fib["b"]-res_fib["a"], "F_seq": res_fib["F_sequence_used"]},
}

# Выведем читабельно результаты
print("Результаты для варианта 24: f(x) = arcsin(x), отрезок [0.8, 1.0], Δ = {:.0e}".format(delta))
print("\nМетод дихотомии:")
print("  Итоговый отрезок: [{:.12f}, {:.12f}]".format(results["dichotomy"]["a"], results["dichotomy"]["b"]))
print("  Длина интервала: {:.12e}".format(results["dichotomy"]["interval_length"]))
print("  Приближённый x_min (середина): {:.12f}".format(results["dichotomy"]["x_min"]))
print("  f(x_min) = {:.12e}".format(results["dichotomy"]["f_min"]))
print("  Число вычислений f: {}".format(results["dichotomy"]["evals"]))

print("\nМетод золотого сечения:")
print("  Итоговый отрезок: [{:.12f}, {:.12f}]".format(results["golden"]["a"], results["golden"]["b"]))
print("  Длина интервала: {:.12e}".format(results["golden"]["interval_length"]))
print("  Приближённый x_min (середина): {:.12f}".format(results["golden"]["x_min"]))
print("  f(x_min) = {:.12e}".format(results["golden"]["f_min"]))
print("  Число вычислений f: {}".format(results["golden"]["evals"]))

print("\nМетод Фибоначчи (с числом измерений, равным числу вычислений в золотом сечении = {}):".format(N_for_fib))
print("  Итоговый отрезок: [{:.12f}, {:.12f}]".format(results["fibonacci"]["a"], results["fibonacci"]["b"]))
print("  Длина интервала: {:.12e}".format(results["fibonacci"]["interval_length"]))
print("  Приближённый x_min (середина): {:.12f}".format(results["fibonacci"]["x_min"]))
print("  f(x_min) = {:.12e}".format(results["fibonacci"]["f_min"]))
print("  Число вычислений f: {}".format(results["fibonacci"]["evals"]))

# Также выведем сравнения
print("\nСравнение по числу вычислений и точности:")
print("  Golden секция требует меньше вычислений, чем дихотомия: {}".format(res_gold["evals"] < res_dich["evals"]))
print("  При прочих равных, длина интервала у Фибоначчи меньше чем у золотого сечения: {}".format(results["fibonacci"]["interval_length"] < results["golden"]["interval_length"]))
