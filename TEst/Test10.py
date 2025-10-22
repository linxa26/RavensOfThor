from utils import add, del_nam, load_dict, save_dict

filename = "file.txt"
dikt = load_dict(filename)

while True:
    lol = input("Что делаем? look / add / del / exit: ").strip().lower()

    if lol == "add":
        k = input("Номер задачи: ")
        v = input("Текст задачи: ")
        print(add(filename, dikt, k, v))

    elif lol == "look":
        if dikt:
            for key, value in dikt.items():
                print(f"{key}: {value}")
        else:
            print("Пока пусто")

    elif lol == "del":
        k = input("Что удалить (номер задачи): ")
        print(del_nam(filename, dikt, k))

    elif lol in ("exit", "w"):
        print("Пока!")
        break

    else:
        print("Команда не распознана. Введи: look / add / del / exit")
