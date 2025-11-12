import math

a = float(input("Введите a: "))
b = float(input("Введите b: "))
x = float(input("Введите x (x >= 0): "))  # корень из отрицательного числа нельзя!

y = a * math.sqrt(x) + b * x * x

print("y =", y)
