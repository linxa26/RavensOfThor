eng = {"cat": "кот", "dog": "собака"}


def find(word):
    if word in eng:
        print(f" Yes, we have {eng[word]}")
    elif word not in eng:
        print("Not in zoo")


while True:
    lol = input("Hi, do you want a pet? Y/N? ")
    if lol.lower() == "y":
        lol_1 = str(input("Hi, which pet do you want? "))
        find(lol_1)
    elif lol.lower() == "n":
        print("ok, buy!")
        break
    else:
        print("What do you say?")