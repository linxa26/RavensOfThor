import math


def plus(a, b):
    return a + b


def minus(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def root(a, b):
    return math.sqrt(a)


def degree(a, b):
    return a ** b


while True:
    lol_3 = input("You want to count someting? Y/N ")
    if lol_3 == "Y":
        print("Привет, я твой консольный калькулятор")
        a = int(input("Введи первое число "))
        b = int(input("Введи второе число "))
        lol = input("Выбери действие:  + , - , * , /, √, ^ ")
        if lol == "+":
            print(plus(a, b))
        elif lol == "-":
            print(minus(a, b))
        elif lol == "*":
            print(multiply(a, b))
        elif lol == "/":
            print(divide(a, b))
        elif lol == "√":
            print(root(a, b))
        elif lol == "^":
            print(degree(a, b))
        else:
            "Неизвестная операция"
    else:
        print("ok, buy!")
    break
