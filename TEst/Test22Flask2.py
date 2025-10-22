import json

lol = ("Вася, Гурген сказал, что он здесь главный!")


def vasya(func):
    def petya():
        print(f"Привет,  я оборачиваю функцию {func.__name__}")
        print(f"Знаешь,{func()} ")

    return petya


@vasya
def word():
    with open("text1.json", "w") as file:
        json.dump(lol, file)
    with open("text1.json", "r") as file:
        return json.load(file)


word()
