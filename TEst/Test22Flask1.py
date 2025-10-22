def decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Запускаем функцию!{func.__name__}")
        func(*args, **kwargs)
        print("Закончили!\n")
    return wrapper

@decorator
def hello():
    print("Привет!")

@decorator
def greet(name):
    print(f"Привет, {name}!")

@decorator
def add(a, b):
    print(f"{a} + {b} = {a + b}")

hello()
greet("Вася")
add(3, 5)