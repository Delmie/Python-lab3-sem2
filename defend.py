import numpy as np
n = int(input("Введите коичество чисел = "))
arr = np.zeros(n)
for i in range(n):
    arr[i] = int(input(f"Введите элемент {i}: "))
test = 0
i = 0
while test == 0:
    if arr[i] % 3 == 0:
        num_index = i
        min_num = arr[i]
        test = 1
    i = i + 1
for i in range(num_index + 1, n):
    if arr[i] % 3 == 0:
        if min_num > arr[i]:
            min_num = arr[i]
print(min_num)