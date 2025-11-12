import math

a = float(input("Введите a: "))
x = float(input("Введите x: "))

y = a / (x * x + 1) - math.cos(2 * x - 1)

print("y =", y)
