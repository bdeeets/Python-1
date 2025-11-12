import math

# Вводим a и x
a = float(input("Введите a: "))
x = float(input("Введите x: "))

# Считаем y
y = a * x * x + math.cos(2 * x + 1)

# Выводим
print("y =", y)
