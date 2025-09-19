from method import dichotomy_method, golden_section_method, fibonacci_method
import sympy as sp


# Параметры задачи
a0 = -1.0
b0 = 0.8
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

# --- Аналитическое исследование функции при поддержке SymPy ---
x = sp.symbols('x', real=True)
f_sym = sp.asin(x)
f_min_sp = sp.minimum(f_sym, x)
f_prime = sp.diff(f_sym, x)
f_prime_simpl = sp.simplify(f_prime)
f_at_08 = sp.N(f_sym.subs(x, sp.Rational(8,10)))
f_at_m10 = sp.N(f_sym.subs(x, -1))

print("АНАЛИТИЧЕСКОЕ ИССЛЕДОВАНИЕ С ПРОВЕРКОЙ ЧЕРЕЗ SymPy")
print("----------------------------------------")
print("Функция f(x) =", f_sym)
print("Первая производная f'(x) =", f_prime_simpl)
print("Минимум через SymPy: ", f_min_sp)
print("\nПоскольку f'(x) = 1/sqrt(1 - x**2) > 0 для x ∈ (-1, 1), функция возрастает на этом интервале.")
print("Следовательно, на отрезке [-1.0, 0.8] минимум достигается в левой границе x = -1.0.")
print("Значения функции в концах отрезка:")
print("  f(-1.0) =", f_at_m10)
print("  f(0.8) =", f_at_08)
print("\nАналитический вывод: минимум на отрезке [-1.0, 0.8] — в точке x = -1.0, f_min = asin(-1.0).")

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
