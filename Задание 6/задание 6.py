import math
task = int(input("Введите номер задачи: "))

# Создадим список для примера (можно вводить вручную или генерировать)
# Для простоты — вводим список вручную
print("Введите элементы списка через пробел:")
elements = input().split()
# Преобразуем в числа
a_list = []
for item in elements:
    a_list.append(float(item))  # можно int, если нужны целые

N = len(a_list)
print(f"Список: {a_list}")
print(f"Количество элементов N = {N}")

# --- ЗАДАЧА 1 ---
if task == 1:
    print("\nЗадача 1: Среднее арифметическое элементов от K до L включительно")
    K = int(input("Введите K (1 ≤ K ≤ L ≤ N): "))
    L = int(input("Введите L (K ≤ L ≤ N): "))
    # Проверяем границы
    if K < 1 or L > N or K > L:
        print("Неверные границы!")
    else:
        total = 0
        count = 0
        for i in range(K - 1, L):  # индексы с 0
            total += a_list[i]
            count += 1
        avg = total / count
        print(f"Среднее арифметическое = {avg}")

# --- ЗАДАЧА 2 ---
elif task == 2:
    print("\nЗадача 2: Сумма всех элементов, кроме элементов от K до L")
    K = int(input("Введите K (1 ≤ K ≤ L ≤ N): "))
    L = int(input("Введите L (K ≤ L ≤ N): "))
    total = 0
    for i in range(N):
        if i < K - 1 or i >= L:  # не в диапазоне [K, L]
            total += a_list[i]
    print(f"Сумма = {total}")

# --- ЗАДАЧА 3 ---
elif task == 3:
    print("\nЗадача 3: Среднее арифметическое всех элементов, кроме от K до L")
    K = int(input("Введите K (1 ≤ K ≤ L ≤ N): "))
    L = int(input("Введите L (K ≤ L ≤ N): "))
    total = 0
    count = 0
    for i in range(N):
        if i < K - 1 or i >= L:  # не в диапазоне [K, L]
            total += a_list[i]
            count += 1
    if count > 0:
        avg = total / count
        print(f"Среднее арифметическое = {avg}")
    else:
        print("Нет элементов вне диапазона!")

# --- ЗАДАЧА 4 ---
elif task == 4:
    print("\nЗадача 4: Вывести чётные числа по возрастанию индексов, затем нечётные по возрастанию индексов")
    even_nums = []
    odd_nums = []
    for i in range(N):
        if a_list[i] % 2 == 0:  # чётное
            even_nums.append(a_list[i])
        else:
            odd_nums.append(a_list[i])
    print("Чётные числа:", even_nums)
    print("Нечётные числа:", odd_nums)

# --- ЗАДАЧА 5 ---
elif task == 5:
    print("\nЗадача 5: Вывести сначала чётные (по возрастанию индексов), потом нечётные (по возрастанию индексов)")
    # То же самое, что задача 4 — просто выводим в нужном порядке
    even_nums = []
    odd_nums = []
    for i in range(N):
        if a_list[i] % 2 == 0:
            even_nums.append(a_list[i])
        else:
            odd_nums.append(a_list[i])
    print("Сначала чётные:", even_nums)
    print("Потом нечётные:", odd_nums)

# --- ЗАДАЧА 6 ---
elif task == 6:
    print("\nЗадача 6: Произведение всех элементов справа от максимального (не включая его)")
    max_val = max(a_list)
    max_index = a_list.index(max_val)
    product = 1
    found_max = False
    for i in range(N):
        if found_max and i != max_index:  # после максимума
            product *= a_list[i]
        if i == max_index:
            found_max = True
    print(f"Произведение = {product}")

# --- ЗАДАЧА 7 ---
elif task == 7:
    print("\nЗадача 7: Сумма элементов между минимальным и максимальным (не включая их)")
    min_val = min(a_list)
    max_val = max(a_list)
    min_index = a_list.index(min_val)
    max_index = a_list.index(max_val)
    # Определим границы
    start = min(min_index, max_index) + 1
    end = max(min_index, max_index)
    total = 0
    for i in range(start, end):
        total += a_list[i]
    print(f"Сумма = {total}")

# --- ЗАДАЧА 8 ---
elif task == 8:
    print("\nЗадача 8: Элементы между минимальным и максимальным (не включая их)")
    min_val = min(a_list)
    max_val = max(a_list)
    min_index = a_list.index(min_val)
    max_index = a_list.index(max_val)
    start = min(min_index, max_index) + 1
    end = max(min_index, max_index)
    elements_between = []
    for i in range(start, end):
        elements_between.append(a_list[i])
    print(f"Элементы между мин и макс: {elements_between}")

# --- ЗАДАЧА 9 ---
elif task == 9:
    print("\nЗадача 9: Увеличить чётные числа на заданное число, нечётные — без изменений")
    add_num = float(input("Введите число, на которое увеличивать чётные: "))
    new_list = []
    for num in a_list:
        if num % 2 == 0:
            new_list.append(num + add_num)
        else:
            new_list.append(num)
    print(f"Новый список: {new_list}")

# --- ЗАДАЧА 10 ---
elif task == 10:
    print("\nЗадача 10: Обнулить нечётные числа, чётные — без изменений")
    new_list = []
    for num in a_list:
        if num % 2 != 0:  # нечётное
            new_list.append(0)
        else:
            new_list.append(num)
    print(f"Новый список: {new_list}")

# --- ЗАДАЧА 11 ---
elif task == 11:
    print("\nЗадача 11: Найти минимальный элемент из элементов с чётными номерами")
    min_even_index = None
    for i in range(0, N, 2):  # чётные индексы: 0, 2, 4, ...
        if min_even_index is None or a_list[i] < min_even_index:
            min_even_index = a_list[i]
    print(f"Минимальный элемент с чётным индексом = {min_even_index}")

# --- ЗАДАЧА 12 ---
elif task == 12:
    print("\nЗадача 12: Найти номера элементов, больших своего правого соседа, и их количество")
    indices = []
    for i in range(N - 1):  # последний элемент не имеет правого соседа
        if a_list[i] > a_list[i + 1]:
            indices.append(i + 1)  # номер элемента (начиная с 1)
    print(f"Номера элементов: {indices}")
    print(f"Количество таких элементов: {len(indices)}")

# --- ЗАДАЧА 13 ---
elif task == 13:
    print("\nЗадача 13: Найти два соседних элемента, сумма которых максимальна")
    max_sum = None
    max_pair = None
    for i in range(N - 1):
        current_sum = a_list[i] + a_list[i + 1]
        if max_sum is None or current_sum > max_sum:
            max_sum = current_sum
            max_pair = (a_list[i], a_list[i + 1])
    print(f"Максимальная сумма = {max_sum}")
    print(f"Элементы: {max_pair}")

# --- ЗАДАЧА 14 ---
elif task == 14:
    print("\nЗадача 14: Номера мест минимального и максимального элементов")
    min_val = min(a_list)
    max_val = max(a_list)
    min_index = a_list.index(min_val) + 1  # номер с 1
    max_index = a_list.index(max_val) + 1
    print(f"Минимальный элемент на месте {min_index}")
    print(f"Максимальный элемент на месте {max_index}")

# --- ЗАДАЧА 15 ---
elif task == 15:
    print("\nЗадача 15: Сформировать список размера N: первый = A, второй = B, остальные = сумме двух предыдущих")
    A = float(input("Введите A: "))
    B = float(input("Введите B: "))
    new_list = [A, B]
    for i in range(2, N):
        next_val = new_list[i - 1] + new_list[i - 2]
        new_list.append(next_val)
    print(f"Новый список: {new_list}")

else:
    print("Ошибка! Номер задачи должен быть от 1 до 15.")

print("\n=== Конец Кода 2 (Списки) ===")
