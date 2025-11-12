task = int(input("Введите номер задачи: "))

# --- ЗАДАЧА 1 ---
if task == 1:
    print("\nЗадача 1: Вывести N раз число K")
    K = int(input("Введите целое число K: "))
    N = int(input("Введите целое число N > 0: "))
    for i in range(N):
        print(K)

# --- ЗАДАЧА 2 ---
elif task == 2:
    print("\nЗадача 2: Вывести все целые числа от A до B включительно")
    A = int(input("Введите A: "))
    B = int(input("Введите B (A < B): "))
    for i in range(A, B + 1):
        print(i)

# --- ЗАДАЧА 3 ---
elif task == 3:
    print("\nЗадача 3: Вывести все целые числа от B до A включительно (убывание)")
    A = int(input("Введите A: "))
    B = int(input("Введите B (A < B): "))
    for i in range(B, A - 1, -1):
        print(i)

# --- ЗАДАЧА 4 ---
elif task == 4:
    print("\nЗадача 4: Вывести стоимость 1, 2, ..., 10 штук товара")
    price = 20.4  # цена одной штуки
    for i in range(1, 11):
        cost = i * price
        print(f"{i} штук стоит {cost} руб.")

# --- ЗАДАЧА 5 ---
elif task == 5:
    print("\nЗадача 5: Вывести квадраты чисел от A до B с шагом H")
    A = float(input("Введите A: "))
    B = float(input("Введите B (A < B): "))
    H = float(input("Введите шаг H: "))
    current = A
    while current <= B:
        square = current * current
        print(f"x = {current}, x² = {square}")
        current += H

# --- ЗАДАЧА 6 ---
elif task == 6:
    print("\nЗадача 6: Вывести положительные числа из диапазона [A, B] с шагом H")
    A = float(input("Введите A: "))
    B = float(input("Введите B (A < B): "))
    H = float(input("Введите шаг H: "))
    current = A
    while current <= B:
        if current > 0:
            print(current)
        current += H

# --- ЗАДАЧА 7 ---
elif task == 7:
    print("\nЗадача 7: Найти сумму всех целых чисел от A до B включительно")
    A = int(input("Введите A: "))
    B = int(input("Введите B (A < B): "))
    total = 0
    for i in range(A, B + 1):
        total += i
    print(f"Сумма = {total}")

# --- ЗАДАЧА 8 ---
elif task == 8:
    print("\nЗадача 8: Найти произведение всех целых чисел от A до B включительно")
    A = int(input("Введите A: "))
    B = int(input("Введите B (A < B): "))
    product = 1
    for i in range(A, B + 1):
        product *= i
    print(f"Произведение = {product}")

# --- ЗАДАЧА 9 ---
elif task == 9:
    print("\nЗадача 9: Найти сумму квадратов всех целых чисел от A до B включительно")
    A = int(input("Введите A: "))
    B = int(input("Введите B (A < B): "))
    total = 0
    for i in range(A, B + 1):
        total += i * i
    print(f"Сумма квадратов = {total}")

# --- ЗАДАЧА 10 ---
elif task == 10:
    print("\nЗадача 10: Вывести стоимость 1, 1.2, 1.4, ..., 2 кг конфет")
    price_per_kg = float(input("Введите цену за 1 кг: "))
    weight = 1.0
    while weight <= 2.0:
        cost = weight * price_per_kg
        print(f"{weight} кг стоит {cost} руб.")
        weight += 0.2

# --- ЗАДАЧА 11 ---
elif task == 11:
    print("\nЗадача 11: Найти квадрат числа N по формуле N² = 1 + 3 + 5 + ... + (2N-1)")
    N = int(input("Введите положительное целое число N: "))
    total = 0
    for i in range(1, 2*N, 2):  # нечётные числа: 1, 3, 5, ..., 2N-1
        total += i
    print(f"N² = {total}")  # должно быть равно N*N

# --- ЗАДАЧА 12 ---
elif task == 12:
    print("\nЗадача 12: Вывести целые числа от 1 до N")
    N = int(input("Введите положительное целое число N: "))
    for i in range(1, N + 1):
        print(i)

# --- ЗАДАЧА 13 ---
elif task == 13:
    print("\nЗадача 13: Найти наибольшее целое K, такое что N·K² ≤ N")
    N = int(input("Введите положительное целое число N: "))
    K = 1
    while K * K <= N:  # пока K² ≤ N
        K += 1
    K -= 1  # вернёмся на шаг назад
    print(f"Наибольшее K = {K}")

# --- ЗАДАЧА 14 ---
elif task == 14:
    print("\nЗадача 14: Найти наименьшее целое K, такое что 3^K > N")
    N = int(input("Введите целое число N > 1: "))
    K = 0
    power = 1  # 3^0 = 1
    while power <= N:
        K += 1
        power *= 3
    print(f"Наименьшее K = {K}")

# --- ЗАДАЧА 15 ---
elif task == 15:
    print("\nЗадача 15: Разбить отрезок [A,B] на N равных частей и вывести длину отрезков и точки")
    A = float(input("Введите A: "))
    B = float(input("Введите B (A < B): "))
    N = int(input("Введите N > 1: "))
    H = (B - A) / N  # длина каждого отрезка
    print(f"Длина каждого отрезка H = {H}")
    print("Точки разбиения:")
    current = A
    for i in range(N + 1):
        print(f"Точка {i}: {current}")
        current += H

else:
    print("Ошибка! Номер задачи должен быть от 1 до 15.")
