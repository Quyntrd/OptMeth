# Все функции возвращают: a, b, evals, actual_error, x_min, f_min, history.
# Параметры: a0 = -1.0, b0 = 0.8, delta = 1e-5.

import math
from typing import Dict, List
import sympy as sp

# Символьные переменные и функция
x = sp.symbols('x', real=True)
f_sym = sp.asin(x)
f_prime = sp.diff(f_sym, x)
f_prime_simpl = sp.simplify(f_prime)
f_at_m1 = sp.N(f_sym.subs(x, -1))
f_at_08 = sp.N(f_sym.subs(x, sp.Rational(8,10)))

# Числовая функция
def f(x_val: float) -> float:
    return math.asin(x_val)

# Методы
def dichotomy_method(a: float, b: float, delta: float, eps: float=1e-7) -> Dict:
    evals = 0
    history = []
    if a >= b:
        raise ValueError("Нижняя граница a должна быть меньше верхней b.")
    while (b - a) > delta:
        mid = (a + b) / 2.0
        x1 = mid - eps
        x2 = mid + eps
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
    return {"method":"dichotomy","a":a,"b":b,"evals":evals,"actual_error":b-a,"x_min":x_min,"f_min":f(x_min),"history":history}

def golden_section_method(a: float, b: float, delta: float) -> Dict:
    if a >= b:
        raise ValueError("Нижняя граница a должна быть меньше верхней b.")
    phi = (math.sqrt(5) - 1) / 2.0
    evals = 0
    x1 = b - phi * (b - a)
    x2 = a + phi * (b - a)
    f1 = f(x1); evals += 1
    f2 = f(x2); evals += 1
    history = [(a, b, x1, x2, f1, f2)]
    while (b - a) > delta:
        if f1 < f2:
            b = x2
            x2 = x1; f2 = f1
            x1 = b - phi * (b - a)
            if x1 < a: x1 = a
            if x1 > b: x1 = b
            f1 = f(x1); evals += 1
        else:
            a = x1
            x1 = x2; f1 = f2
            x2 = a + phi * (b - a)
            if x2 < a: x2 = a
            if x2 > b: x2 = b
            f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
    x_min = (a + b) / 2.0
    return {"method":"golden_section","a":a,"b":b,"evals":evals,"actual_error":b-a,"x_min":x_min,"f_min":f(x_min),"history":history}

def fibonacci_sequence_Fmath(n: int) -> List[int]:
    if n < 0:
        return []
    F = [0] * (n + 1)
    if n >= 0: F[0] = 0
    if n >= 1: F[1] = 1
    for i in range(2, n + 1):
        F[i] = F[i-1] + F[i-2]
    return F

def fibonacci_method(a: float, b: float, N: int) -> Dict:
    if a >= b:
        raise ValueError("Нижняя граница a должна быть меньше верхней b.")
    if N < 2:
        raise ValueError("N должно быть не меньше 2 для метода Фибоначчи.")
    F = fibonacci_sequence_Fmath(N)
    evals = 0
    history = []
    k = N
    def Fm(i: int) -> int:
        if i < 0: return 0
        return F[i]
    x1 = a + (Fm(k-2) / Fm(k)) * (b - a) if Fm(k) != 0 else a
    x2 = a + (Fm(k-1) / Fm(k)) * (b - a) if Fm(k) != 0 else b
    if x1 < a: x1 = a
    if x1 > b: x1 = b
    if x2 < a: x2 = a
    if x2 > b: x2 = b
    f1 = f(x1); evals += 1
    f2 = f(x2); evals += 1
    history.append((a, b, x1, x2, f1, f2))
    for i in range(1, N-1):
        if f1 < f2:
            b = x2
            x2 = x1; f2 = f1
            k -= 1
            x1 = a + (Fm(k-2) / Fm(k)) * (b - a) if Fm(k) != 0 else a
            if x1 < a: x1 = a
            if x1 > b: x1 = b
            f1 = f(x1); evals += 1
        else:
            a = x1
            x1 = x2; f1 = f2
            k -= 1
            x2 = a + (Fm(k-1) / Fm(k)) * (b - a) if Fm(k) != 0 else b
            if x2 < a: x2 = a
            if x2 > b: x2 = b
            f2 = f(x2); evals += 1
        history.append((a, b, x1, x2, f1, f2))
    x_min = (a + b) / 2.0
    return {"method":"fibonacci","a":a,"b":b,"evals":evals,"actual_error":b-a,"x_min":x_min,"f_min":f(x_min),"history":history,"F_sequence_used":F}

# Запуск для нового отрезка [-1, 0.8]
a0 = -1.0
b0 = 0.8
delta = 1e-5

# Аналитика
analytic_min_x = None
analytic_min_fx = None
# По теории f'(x) = 1/sqrt(1-x^2) > 0 на (-1,1), следовательно f возрастает => минимум в левой границе a0 = -1.0
analytic_min_x = a0
analytic_min_fx = float(f_sym.subs(x, a0))

# Численные методы
res_dich = dichotomy_method(a0, b0, delta, eps=1e-7)
res_gold = golden_section_method(a0, b0, delta)
N_for_fib = res_gold["evals"] if res_gold["evals"] >= 2 else 2
res_fib = fibonacci_method(a0, b0, N_for_fib)

# Вывод результатов
print("АНАЛИТИЧЕСКИЙ МИНИМУМ: x_min =", analytic_min_x, ", f_min =", analytic_min_fx)
print("\nМетод дихотомии:")
print("  a =", res_dich["a"])
print("  b =", res_dich["b"])
print("  evals =", res_dich["evals"])
print("  actual_error =", res_dich["actual_error"])
print("  x_min =", res_dich["x_min"])
print("  f_min =", res_dich["f_min"])

print("\nМетод золотого сечения:")
print("  a =", res_gold["a"])
print("  b =", res_gold["b"])
print("  evals =", res_gold["evals"])
print("  actual_error =", res_gold["actual_error"])
print("  x_min =", res_gold["x_min"])
print("  f_min =", res_gold["f_min"])

print(f"\nМетод Фибоначчи (N = {N_for_fib}):")
print("  a =", res_fib["a"])
print("  b =", res_fib["b"])
print("  evals =", res_fib["evals"])
print("  actual_error =", res_fib["actual_error"])
print("  x_min =", res_fib["x_min"])
print("  f_min =", res_fib["f_min"])

# Найдём минимальное N, при котором Фибоначчи даст actual_error <= golden.actual_error
gold_len = res_gold["actual_error"]
minN = None
for N in range(2, 301):
    res_try = fibonacci_method(a0, b0, N)
    if res_try["actual_error"] <= gold_len:
        minN = (N, res_try)
        break

if minN is not None:
    Nmin, res_min = minN
    print(f"\nМинимальное N, при котором длина результата Фибоначчи <= длине золотого сечения: N = {Nmin}")
    print("  Длина интервала при этом =", res_min["actual_error"])
    print("  Итоговый отрезок: [{}, {}]".format(res_min["a"], res_min["b"]))
else:
    print("\nНе найдено N в диапазоне 2..300.")

