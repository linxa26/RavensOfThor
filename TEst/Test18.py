from Test17 import Cat

cat_name = input("Choose name of the Cat: ")
age = input("Choose age of the Cat: ")
walk = input("Choose were he go: ")

cat_game = Cat(f"Kот {cat_name},", f" в свои {age} лет", f" {walk}")
cat_game.meow()  # Что выведет?
cat_game.trip_1()
