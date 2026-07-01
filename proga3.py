from modules.menu import menu

continue_program = True
while continue_program == True:
    entered_number = menu()
    if entered_number == 1:
        from modules.circle import circle_length
        circle_length()
    elif entered_number == 2:
        from modules.straight import straight_length
        straight_length()
    elif entered_number == 3:
        from modules.ellipse import elipse_length
        elipse_length()
    elif entered_number == 4:
        continue_program = False
    else:
        print("Ошибка, такого пункта нет. Попробуйте снова.")
        continue_program = True
