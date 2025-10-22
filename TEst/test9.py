import json

filename = "file.txt"


def save_dict(d):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def load_dict():
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


# загружаем состояние при старте
dikt = {"Задача №1": "Сходить в магазин"}
save_dict(dikt)
dikt = load_dict()


def add(word1, word2):
    dikt[word1] = word2  # накапливаем в памяти
    save_dict(dikt)  # и сохраняем в файл
    return f"{word1} добавлен со значением {word2}"


def del_nam(word):
    if word in dikt:
        del dikt[word]
        save_dict(dikt)
        return "Задача удалена"
    else:
        return "Такой задачи нет"


while True:
    lol = input("Что делаем? look / add / del / exit: ").strip().lower()

    if lol == "add":
        k = input("Номер задачи: ")
        v = input("Текст задачи: ")
        print(add(k, v))

    elif lol == "look":
        # печатаем из памяти (или можно из файла: load_dict())
        for key, value in dikt.items():
            print(f"{key}: {value}") if dikt else print("Пока пусто")

    elif lol == "del":
        k = input("Что удалить (номер задачи): ")
        print(del_nam(k))

    elif lol in ("exit", "w"):
        print("Пока!")
        break

    else:
        print("Команда не распознана. Введи: look / add / del / exit")
