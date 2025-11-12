print("Введите элементы списка через пробел:")
elements = input().split()
a_list = []
for item in elements:
    a_list.append(float(item))  # можно int, если нужны целые
print(f"Ваш список: {a_list}")
# --- ЗАДАЧА 1 ---
task = int(input("\nВыберите задачу от 1 до 15: "))

if task == 1:
    print("\nЗадача 1: Выбрать все нечётные числа и упорядочить по убыванию")
    odd_nums = []
    for num in a_list:
        if num % 2 != 0:  # нечётное
            odd_nums.append(num)
    odd_nums.sort(reverse=True)  # по убыванию
    print(f"Нечётные числа (по убыванию): {odd_nums}")

# --- ЗАДАЧА 2 ---
elif task == 2:
    print("\nЗадача 2: Выбрать все положительные числа и упорядочить по возрастанию")
    positive_nums = []
    for num in a_list:
        if num > 0:
            positive_nums.append(num)
    positive_nums.sort()  # по возрастанию
    print(f"Положительные числа (по возрастанию): {positive_nums}")

# --- ЗАДАЧА 3 ---
elif task == 3:
    print("\nЗадача 3: Выбрать все положительные числа и упорядочить по убыванию")
    positive_nums = []
    for num in a_list:
        if num > 0:
            positive_nums.append(num)
    positive_nums.sort(reverse=True)  # по убыванию
    print(f"Положительные числа (по убыванию): {positive_nums}")

# --- ЗАДАЧА 4 ---
elif task == 4:
    print("\nЗадача 4: Выбрать все чётные числа и упорядочить по возрастанию")
    even_nums = []
    for num in a_list:
        if num % 2 == 0:  # чётное
            even_nums.append(num)
    even_nums.sort()  # по возрастанию
    print(f"Чётные числа (по возрастанию): {even_nums}")

# --- ЗАДАЧА 5 ---
elif task == 5:
    print("\nЗадача 5: Выбрать все числа больше заданного K и упорядочить по возрастанию")
    K = float(input("Введите K: "))
    big_nums = []
    for num in a_list:
        if num > K:
            big_nums.append(num)
    big_nums.sort()  # по возрастанию
    print(f"Числа > {K} (по возрастанию): {big_nums}")

# --- ЗАДАЧА 6 ---
elif task == 6:
    print("\nЗадача 6: Выбрать все числа больше 10 и упорядочить по возрастанию")
    big_nums = []
    for num in a_list:
        if num > 10:
            big_nums.append(num)
    big_nums.sort()  # по возрастанию
    print(f"Числа > 10 (по возрастанию): {big_nums}")

# --- ЗАДАЧА 7 ---
elif task == 7:
    print("\nЗадача 7: Выбрать все числа, кратные 5, и упорядочить по убыванию")
    mult_5 = []
    for num in a_list:
        if num % 5 == 0:  # кратно 5
            mult_5.append(num)
    mult_5.sort(reverse=True)  # по убыванию
    print(f"Кратные 5 (по убыванию): {mult_5}")

# --- ЗАДАЧА 8 ---
elif task == 8:
    print("\nЗадача 8: Выбрать все числа меньше заданного K и упорядочить по возрастанию")
    K = float(input("Введите K: "))
    small_nums = []
    for num in a_list:
        if num < K:
            small_nums.append(num)
    small_nums.sort()  # по возрастанию
    print(f"Числа < {K} (по возрастанию): {small_nums}")

# --- ЗАДАЧА 9 ---
elif task == 9:
    print("\nЗадача 9: Выбрать все числа меньше 15 и упорядочить по убыванию")
    small_nums = []
    for num in a_list:
        if num < 15:
            small_nums.append(num)
    small_nums.sort(reverse=True)  # по убыванию
    print(f"Числа < 15 (по убыванию): {small_nums}")

# --- ЗАДАЧА 10 ---
elif task == 10:
    print("\nЗадача 10: Выбрать все числа, кратные 3, и упорядочить по возрастанию")
    mult_3 = []
    for num in a_list:
        if num % 3 == 0:  # кратно 3
            mult_3.append(num)
    mult_3.sort()  # по возрастанию
    print(f"Кратные 3 (по возрастанию): {mult_3}")

# --- ЗАДАЧА 11 ---
elif task == 11:
    print("\nЗадача 11: Выбрать все числа, большие заданного K, и упорядочить по убыванию")
    K = float(input("Введите K: "))
    big_nums = []
    for num in a_list:
        if num > K:
            big_nums.append(num)
    big_nums.sort(reverse=True)  # по убыванию
    print(f"Числа > {K} (по убыванию): {big_nums}")

# --- ЗАДАЧА 12 ---
elif task == 12:
    print("\nЗадача 12: Выбрать все отрицательные числа и упорядочить по возрастанию")
    negative_nums = []
    for num in a_list:
        if num < 0:
            negative_nums.append(num)
    negative_nums.sort()  # по возрастанию
    print(f"Отрицательные числа (по возрастанию): {negative_nums}")

# --- ЗАДАЧА 13 ---
elif task == 13:
    print("\nЗадача 13: Выбрать все числа на нечётных позициях (индексах) и упорядочить по убыванию")
    odd_index_nums = []
    for i in range(1, len(a_list), 2):  # нечётные индексы: 1, 3, 5...
        odd_index_nums.append(a_list[i])
    odd_index_nums.sort(reverse=True)  # по убыванию
    print(f"Числа на нечётных позициях (по убыванию): {odd_index_nums}")

# --- ЗАДАЧА 14 ---
elif task == 14:
    print("\nЗадача 14: Выбрать все двузначные числа и упорядочить по возрастанию")
    two_digit_nums = []
    for num in a_list:
        if 10 <= abs(num) <= 99:  # двузначное (с учётом знака)
            two_digit_nums.append(num)
    two_digit_nums.sort()  # по возрастанию
    print(f"Двузначные числа (по возрастанию): {two_digit_nums}")

# --- ЗАДАЧА 15 ---
elif task == 15:
    print("\nЗадача 15: Выбрать все числа на чётных позициях (индексах) и упорядочить по возрастанию")
    even_index_nums = []
    for i in range(0, len(a_list), 2):  # чётные индексы: 0, 2, 4...
        even_index_nums.append(a_list[i])
    even_index_nums.sort()  # по возрастанию
    print(f"Числа на чётных позициях (по возрастанию): {even_index_nums}")

else:
    print("Ошибка! Номер задачи должен быть от 1 до 15.")
