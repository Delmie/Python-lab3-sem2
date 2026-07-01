from math import *

x = float(input("Введите x: "))
y = float(input("Введите y: "))
z = lambda x,y: exp(0.25 * x * y) + sin(x * y) * sin(x * y)
z1 = z(x, y)
print("Значение выражения exp(0,25 * x * y) + sin(x * y) * sin(x * y) =", z1)