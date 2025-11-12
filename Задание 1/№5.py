import math

a = float(input("Введите a: "))
x = float(input("Введите x: "))

y = (x * x) / a + math.cos(2 * x - 1)

print("y =", y)
