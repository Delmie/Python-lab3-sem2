from math import sqrt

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
