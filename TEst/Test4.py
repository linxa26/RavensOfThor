while True:
    lol = input("Do you want to play? Y N ")

    if lol.upper() == "Y":  # если пользователь хочет играть
        try:
            x = int(input("Введи число: "))
            print(10 / x)
        except ZeroDivisionError:
            print("На ноль делить нельзя!")
        except ValueError:
            print("Нужно ввести число, а не текст!")

    elif lol.upper() == "N":  # если отказался
        print("ok, bye!")
        break  # выходим из цикла

    else:
        print("Не понял тебя, введи Y или N")