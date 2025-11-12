task = int(input("Введите номер задачи: "))

# --- ЗАДАЧА 1 ---
if task == 1:
    print("\nЗадача 1: y = { ax²+1, x>0; ax-1, x≤0 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x > 0:
        y = a * x * x + 1
    else:
        y = a * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 2 ---
elif task == 2:
    print("\nЗадача 2: y = { ax+1, x≥1; x²-1, x<1 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x >= 1:
        y = a * x + 1
    else:
        y = x * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 3 ---
elif task == 3:
    print("\nЗадача 3: y = { 3a², x<0; 4ax-1, x≥0 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x < 0:
        y = 3 * a * a
    else:
        y = 4 * a * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 4 ---
elif task == 4:
    print("\nЗадача 4: y = { 3a², x>4; 3x-1, x≤4 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x > 4:
        y = 3 * a * a
    else:
        y = 3 * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 5 ---
elif task == 5:
    print("\nЗадача 5: y = { 3ax-2, x>2; 3a²-2x, x≤2 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x > 2:
        y = 3 * a * x - 2
    else:
        y = 3 * a * a - 2 * x
    print(f"y = {y}")

# --- ЗАДАЧА 6 ---
elif task == 6:
    print("\nЗадача 6: y = { 2ax²-1, x>1; x, x≤1 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x > 1:
        y = 2 * a * x * x - 1
    else:
        y = x
    print(f"y = {y}")

# --- ЗАДАЧА 7 ---
elif task == 7:
    print("\nЗадача 7: y = { x², x>2; 2a-1, x≤2 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x > 2:
        y = x * x
    else:
        y = 2 * a - 1
    print(f"y = {y}")

# --- ЗАДАЧА 8 ---
elif task == 8:
    print("\nЗадача 8: y = { cos(2x-1), x>2; sin(3x+1), x≤2 }")
    x = float(input("Введите x: "))
    if x > 2:
        y = math.cos(2 * x - 1)
    else:
        y = math.sin(3 * x + 1)
    print(f"y = {y}")

# --- ЗАДАЧА 9 ---
elif task == 9:
    print("\nЗадача 9: y = { 2x³-2x-1, x>2; 3x²-2x+1, x≤2 }")
    x = float(input("Введите x: "))
    if x > 2:
        y = 2 * x * x * x - 2 * x - 1
    else:
        y = 3 * x * x - 2 * x + 1
    print(f"y = {y}")

# --- ЗАДАЧА 10 ---
elif task == 10:
    print("\nЗадача 10: y = { 3ax²-1, x>1; 1/a, x≤1 }")
    a = float(input("Введите a (a ≠ 0): "))
    x = float(input("Введите x: "))
    if x > 1:
        y = 3 * a * x * x - 1
    else:
        y = 1 / a
    print(f"y = {y}")

# --- ЗАДАЧА 11 ---
elif task == 11:
    print("\nЗадача 11: y = { a√x+1, x≥0; ax-1, x<0 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x: "))
    if x >= 0:
        y = a * math.sqrt(x + 1)
    else:
        y = a * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 12 ---
elif task == 12:
    print("\nЗадача 12: y = { √x+a, x≥0; a/x-1, x<0 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x (x≠0 при x<0): "))
    if x >= 0:
        y = math.sqrt(x) + a
    else:
        y = a / x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 13 ---
elif task == 13:
    print("\nЗадача 13: y = { 1/x+a, x>0; x²-1, x≤0 }")
    a = float(input("Введите a: "))
    x = float(input("Введите x (x≠0 при x>0): "))
    if x > 0:
        y = 1 / x + a
    else:
        y = x * x - 1
    print(f"y = {y}")

# --- ЗАДАЧА 14 ---
elif task == 14:
    print("\nЗадача 14: y = { cosx, x>π/2; sinx, x≤π/2 }")
    x = float(input("Введите x: "))
    if x > math.pi / 2:
        y = math.cos(x)
    else:
        y = math.sin(x)
    print(f"y = {y}")

# --- ЗАДАЧА 15 ---
elif task == 15:
    print("\nЗадача 15: y = { √(x-2), x>2; (x-2)²+1, x≤2 }")
    x = float(input("Введите x: "))
    if x > 2:
        y = math.sqrt(x - 2)
    else:
        y = (x - 2) * (x - 2) + 1
    print(f"y = {y}")

else:
    print("Ошибка! Номер задачи должен быть от 1 до 15.")
