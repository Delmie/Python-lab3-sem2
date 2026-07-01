from math import *

def elipse_length():
    main_axle = int(input("Введите значение главной полуоси: "))
    minor_axle = int(input("Введите значение малой полуоси: "))
    L = 4 * pi * main_axle * minor_axle + ((main_axle - minor_axle) ** 2) / (main_axle + minor_axle)
    print("Длина эллипса: ", L)
    continue_program = True
    while continue_program == True:
        print("Выполнить ещё одну операцию?")
        print("1.Да")
        print("2.Нет")
        entered_number = int(input())
        if entered_number == 1:
            return True
        elif entered_number == 2:
            exit()
        else:
            print("Ошибка, такого пункта нет. Попробуйте снова.")
            continue_program = True