def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b != 0:
            return a / b
        else:
            return "Ошибка: деление на ноль"
    else:
        return "Неизвестная операция"


# главный цикл
while True:
    lol = input("Привет, хочешь покалькуляторить? да/нет: ")

    if lol.lower() == "да":
        x = int(input("Введи первое число: "))
        y = int(input("Введи второе число: "))
        op = input("Выбери операцию (+, -, *, /): ")

        result = calculator(x, y, op)   # вызов функции
        print("Результат:", result)

    elif lol.lower() == "нет":
        print("Ок, выходим из калькулятора. Пока!")
        break

    else:
        print("Не понял тебя. Напиши 'да' или 'нет'.")
