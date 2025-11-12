import math

a = float(input("Введите a: "))
x = float(input("Введите x: "))

y = a * x * x * x + math.cos(3 * x + 1)

print("y =", y)
