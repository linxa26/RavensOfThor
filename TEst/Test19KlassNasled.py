class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def meow(self):
        print(f"{self.name} ({self.age}) говорит: Мяу!")


cats = [
    Cat("Мурзик", "5 лет"),
    Cat("Васька", "6 лет"),
    Cat("Пушок", "3 года")
    ]

for cat in cats:
    cat.meow()
    print("cat")
