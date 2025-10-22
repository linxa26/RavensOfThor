from Test16character import Character  # импортируем класс

import random

player = Character("Sue", 100, 20)

while True:
    monster = Character("Goblin", random.randint(50, 90), random.randint(10, 18))
    print("\n🐉 Новый враг появляется: Goblin!")

    while True:
        print("\n--- Новый раунд ---")
        player.show_stats()
        monster.show_stats()

        choice = input("Что будешь делать? (a = атаковать, h = лечиться): ").strip().lower()

        if choice == "a":
            player.hit(monster)
        elif choice == "h":
            player.heal()
        else:
            print("Непонятный выбор. Напиши 'a' или 'h'.")
            continue

        if not monster.is_alive():
            print(f"{monster.name} побеждён!")
            player.gain_exp(50)
            break

        monster.hit(player)
        if not player.is_alive():
            print(f"{player.name} проиграл!")
            exit()
