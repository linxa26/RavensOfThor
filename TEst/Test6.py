Filename = "balance_2.txt"


def load_bal(balance=1000):
    try:
        with open(Filename, "r", encoding="utf-8") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return balance


def save_bal(balance_2):
    with open(Filename, "w", encoding="utf-8") as file:
        file.write(str(balance_2))


def bal():
    balance = load_bal()
    return balance


def balance_plus(value):
    balance = load_bal()
    balance += value
    save_bal(balance)
    return balance


def balance_minus(value):
    balance = load_bal()
    if balance <= value:
        return "not enough money("
    balance -= value
    save_bal(balance)
    return balance


while True:
    lol = input("Hi! Do you want to Take, get or check balance: T, G, Ch or went")

    if lol.lower() == "ch":
        print("Your balance:", bal())
    elif lol.lower() == "g":
        amount = int(input("Get value "))
        print("Your balance:", balance_plus(amount))
    elif lol.lower() == "t":
        amount = int(input("Get value "))
        print(f"Your balance: {balance_minus(amount)}")
    elif lol.lower() == "w":
        print("ok")
        break
    else:
        print("what do you say?")