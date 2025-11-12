import math  # чтобы использовать sin

# Вводим x
x = float(input("Введите x: "))

# Считаем y
y = 3 * x * x + math.sin(x + 2)

# Выводим результат
print("y =", y)