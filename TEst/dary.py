while True:
    program_1 = input("Хочешь прочитать записи или уйти? ")

    if program_1 == "читать":
        program = input("Расскажи как дела сегодня: ")
        with open("diary.txt", "a", encoding="utf-8") as file:
            file.write(f"Сегодня дела: {program}\n")

        with open("diary.txt", "r", encoding="utf-8") as file:
            text = file.read()      # читаем весь файл
            print("Вот твои записи:")
            print(text)

    elif program_1 == "уйти":
        print("пока")
        break

    else:
        print("Ты хз че написал")

