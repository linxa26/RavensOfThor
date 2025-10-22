class Cat:
    def __init__(self, name, age, trip):
        self.name = name
        self.age = age
        self.trip = trip

    def meow(self):
        print(f"{self.name} {self.age}  говорит: Мяу!")

    def trip_1(self):
        print(f"{self.name} пошел гулять {self.trip}")


