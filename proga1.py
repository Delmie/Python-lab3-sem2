from math import *

def menu ():
    print("Вычислить длину")
    print("1.Длина дуги окружности")
    print("2.Длина отрезка прямой")
    print("3.Длина эллипса")
    print("4.Выход")
    entered_number = int(input())
    return entered_number

def circle_length():
    R = int(input("Введите радиус: "))
    angle = int(input("Введите угол: "))
    circle_length_result = (pi * R * angle) / 180
    print("Длина дуги окруности: ", circle_length_result)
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

def straight_length():
    x1 = int(input("Введите x1: "))
    y1 = int(input("Введите y1: "))
    x2 = int(input("Введите x2: "))
    y2 = int(input("Введите y2: "))
    d = sqrt((x1 - x2)**2 + (y1 - y2)**2)
    print("Длина отрезка прямой: ", d)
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
continue_program = True
while continue_program == True:
    entered_number = menu()
    if entered_number == 1:
        circle_length()
    elif entered_number == 2:
        straight_length()
    elif entered_number == 3:
        elipse_length()
    elif entered_number == 4:
        continue_program = False
    else:
        print("Ошибка, такого пункта нет. Попробуйте снова.")
        continue_program = True
