# Найдем минимальное N (число измерений в методе Фибоначчи), при котором длина итогового интервала
# у метода Фибоначчи станет меньше либо равна длине итогового интервала метода золотого сечения,
# полученной выше (gold_interval_length).
gold_interval_length = results["golden"]["interval_length"]
a = a0; b = b0
found = None
for N in range(2, 201):
    resN = fibonacci_method(a, b, N)
    L = resN["b"] - resN["a"]
    if L <= gold_interval_length:
        found = (N, L, resN)
        break

if found is None:
    print("Ни для какого N от 2 до 200 метод Фибоначчи не дал длину интервала <= длине у золотого сечения (при тех же параметрах).")
else:
    Nmin, Lmin, resN = found
    print("Минимальное N для которого длина интервала у Фибоначчи <= длине у золотого сечения: N = {}".format(Nmin))
    print("  Длина интервала при этом: {:.12e}".format(Lmin))
    print("  Итоговый отрезок: [{:.12f}, {:.12f}]".format(resN["a"], resN["b"]))
    print("  Число вычислений f (N): {}".format(resN["evals"]))
