import random


class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.level = 1
        self.exp = 0
        self.next_level = 100
        self.potions = 3  # 💊 добавили зелья

    def hit(self, other):
        if random.random() < 0.2:
            print(f"{self.name} промахивается!")
            return

        is_crit = random.random() < 0.1
        damage = self.attack * 2 if is_crit else self.attack

        if is_crit:
            print(f"💥 КРИТИЧЕСКИЙ УДАР! 💥", end=" ")

        print(f"{self.name} атакует {other.name} на {damage} урона!")
        other.hp -= damage

    def is_alive(self):
        return self.hp > 0

    def show_stats(self):
        print(
            f"{self.name}: {self.hp}/{self.max_hp} HP | Атака: {self.attack} | Уровень: {self.level} | Опыт: {self.exp}/{self.next_level} | Зелья: {self.potions}")

    def gain_exp(self, amount):
        self.exp += amount
        print(f"{self.name} получает {amount} опыта!")

        while self.exp >= self.next_level:
            self.exp -= self.next_level
            self.level += 1
            self.max_hp += 20
            self.attack += 5
            self.hp = self.max_hp
            self.next_level = int(self.next_level * 1.5)
            print(f"🎉 {self.name} повышает уровень! Теперь уровень {self.level}!")
            print(f"✨ Здоровье: {self.max_hp}, Атака: {self.attack}")

    def heal(self):
        if self.potions > 0:
            heal_amount = min(30, self.max_hp - self.hp)
            self.hp += heal_amount
            self.potions -= 1
            print(f"{self.name} выпивает зелье и восстанавливает {heal_amount} HP! Осталось зелий: {self.potions}")
        else:
            print(f"{self.name} пытается выпить зелье... но их больше нет!")


# Игрок
player = Character("Sue", 100, 20)

# Главный игровой цикл
while True:
    # Новый монстр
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
