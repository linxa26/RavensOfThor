FILENAME = "Balance.txt"


# Загружаем баланс при старте
def load_balance(default=1000):
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return default


# Сохраняем баланс в файл
def save_balance(bal):
    with open(FILENAME, "w", encoding="utf-8") as f:
        f.write(str(bal))


# Функции работы с балансом
def bal():
    return load_balance()


def plus(a):
    balance = load_balance()
    balance += a
    save_balance(balance)
    return balance


def minus(b):
    balance = load_balance()
    if b > balance:
        return "Недостаточно средств!"
    balance -= b
    save_balance(balance)
    return balance


# ------------------------------
# Главный цикл банкомата
# ------------------------------
balance = load_balance()

while True:
    lol = input("What would you like to do? take/get/check/quit? ")

    if lol.lower() == "Take":
        amount = int(input("Get value: "))
        print("Ваш текущий баланс:", minus(amount))

    elif lol.lower() == "get":
        amount = int(input("Get value: "))
        print("Ваш текущий баланс:", plus(amount))

    elif lol.lower() == "check":
        print("Ваш баланс:", bal())

    elif lol.lower() == "quit":
        print("ok, buy")
        break

    else:
        print("Unknown command")
