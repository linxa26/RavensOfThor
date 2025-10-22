class Counter:
    def __init__(self):
        self.count = 0


class Counter:
    def __init__(self):
        self.count = 0

    def add_one(self):
        self.count += 1
        print(f"Текущее значение: {self.count}")


c = Counter()  # создаём объект
c.add_one()  # 1
c.add_one()  # 2
c.add_one()  # 3
