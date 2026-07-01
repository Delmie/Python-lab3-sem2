from math import pi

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