import math

a = float(input("Введите a: "))
b = float(input("Введите b: "))
x = float(input("Введите x: "))

y = a * math.sqrt(x * x + 4) - b

print("y =", y)
