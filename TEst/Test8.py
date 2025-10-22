dictionary = {"Иван": "12345", "Мария": "67890"}


def dict_find(word):
    if word in dictionary:
        return f"{word}: {dictionary[word]}"
    else:
        return "Not in dictionary"


def dict_add(word, word2):
    if word in dictionary:
        return f"{word} уже есть, значение: {dictionary[word]}"
    dictionary[word] = word2
    return f"{word} добавлен со значением {word2}"


def del_nam(word):
    if word in dictionary:
        del dictionary[word]
        return dictionary


print(f"Hi, it's our dictionary {dictionary}")
while True:
    lol = input("What do you want to do: find, add or del or went out? F/A/D/W")
    if lol.lower() == "f":
        word = input("Write what do you want to find ")
        print(dict_find(word))
    elif lol.lower() == "a":
        word = input("Write key do you want to add ")
        word2 = input("Write velue do you want to add ")
        print(dict_add(word, word2))
    elif lol.lower() == "d":
        word = input("Write what do you want to del ")
        print(del_nam(word))
    elif lol.lower() == "w":
        print("Ok, bye")
        break
    else:
        print("Unknown command. Try F/A/D/W.")
