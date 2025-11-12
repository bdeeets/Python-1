import math

a = float(input("Введите a: "))
b = float(input("Введите b: "))
x = float(input("Введите x: "))

y = a * x + b * math.sin(2 * x + 2)

print("y =", y)
