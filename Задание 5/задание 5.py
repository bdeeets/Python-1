import math
task = int(input("Введите номер задачи: "))

# --- ЗАДАЧА 1 ---
if task == 1:
    print("\nЗадача 1: Сумма 1/2 + 1/2² + 1/2³ + ... + 1/2ⁿ")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        total += 1 / (2 ** i)
    print(f"Сумма = {total}")

# --- ЗАДАЧА 2 ---
elif task == 2:
    print("\nЗадача 2: Сумма cos x + cos²x/2 + cos³x/3 + ... + cosⁿx/n")
    x = float(input("Введите действительное x: "))
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        term = (math.cos(x) ** i) / i
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 3 ---
elif task == 3:
    print("\nЗадача 3: Сумма 1 - 3 + 3² - 3³ + ... + (-1)ⁿ·3ⁿ")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(0, n + 1):
        term = ((-1) ** i) * (3 ** i)
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 4 ---
elif task == 4:
    print("\nЗадача 4: Сумма 1/sin1 + 1/sin2 + ... + 1/sinn")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        total += 1 / math.sin(i)
    print(f"Сумма = {total}")

# --- ЗАДАЧА 5 ---
elif task == 5:
    print("\nЗадача 5: Сумма 1 - 2³ + 3³ - ... + (-1)ⁿ⁺¹·n³")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        term = ((-1) ** (i + 1)) * (i ** 3)
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 6 ---
elif task == 6:
    print("\nЗадача 6: Сумма cos1 - cos2 + cos3 - ... + (-1)ⁿ⁺¹·cos n")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        term = ((-1) ** (i + 1)) * math.cos(i)
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 7 ---
elif task == 7:
    print("\nЗадача 7: Сумма x - x²/2 + x³/3 - ... + (-1)ⁿ⁻¹·xⁿ/n")
    x = float(input("Введите действительное x (|x| < 1): "))
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        term = ((-1) ** (i - 1)) * (x ** i) / i
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 8 ---
elif task == 8:
    print("\nЗадача 8: Сумма 1! - 2! + 3! - ... + (-1)ⁿ⁺¹·n!")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        # Считаем факториал i
        factorial = 1
        for j in range(1, i + 1):
            factorial *= j
        term = ((-1) ** (i + 1)) * factorial
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 9 ---
elif task == 9:
    print("\nЗадача 9: Сумма sin x + sin x² + sin x³ + ... + sin xⁿ")
    x = float(input("Введите действительное x: "))
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        term = math.sin(x ** i)
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 10 ---
elif task == 10:
    print("\nЗадача 10: Сумма 1 + 1/2! + 1/3! + ... + 1/n!")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        # Считаем факториал i
        factorial = 1
        for j in range(1, i + 1):
            factorial *= j
        total += 1 / factorial
    print(f"Сумма = {total}")

# --- ЗАДАЧА 11 ---
elif task == 11:
    print("\nЗадача 11: Сумма n² + (n+1)² + (n+2)² + ... + (2·n)²")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(n, 2 * n + 1):
        total += i * i
    print(f"Сумма = {total}")

# --- ЗАДАЧА 12 ---
elif task == 12:
    print("\nЗадача 12: Сумма 1! + 2! + 3! + ... + n!")
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(1, n + 1):
        factorial = 1
        for j in range(1, i + 1):
            factorial *= j
        total += factorial
    print(f"Сумма = {total}")

# --- ЗАДАЧА 13 ---
elif task == 13:
    print("\nЗадача 13: Сумма 1 + x + x²/2! + x³/3! + ... + xⁿ/n!")
    x = float(input("Введите действительное x: "))
    n = int(input("Введите натуральное n: "))
    total = 1  # первый член — 1
    for i in range(1, n + 1):
        factorial = 1
        for j in range(1, i + 1):
            factorial *= j
        term = (x ** i) / factorial
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 14 ---
elif task == 14:
    print("\nЗадача 14: Сумма 1 - x + x² - x³ + ... + (-1)ⁿ·xⁿ")
    x = float(input("Введите действительное x: "))
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(0, n + 1):
        term = ((-1) ** i) * (x ** i)
        total += term
    print(f"Сумма = {total}")

# --- ЗАДАЧА 15 ---
elif task == 15:
    print("\nЗадача 15: Сумма x - x³/3 + x⁵/5 - ... + (-1)ⁿ·x^(2n+1)/(2n+1)")
    x = float(input("Введите действительное x (|x| < 1): "))
    n = int(input("Введите натуральное n: "))
    total = 0
    for i in range(0, n + 1):
        power = 2 * i + 1  # нечётная степень: 1, 3, 5, ...
        denominator = 2 * i + 1
        term = ((-1) ** i) * (x ** power) / denominator
        total += term
    print(f"Сумма = {total}")

else:
    print("Ошибка! Номер задачи должен быть от 1 до 15.")
