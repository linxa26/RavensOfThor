import json

my_text = ("Привет, Мир!", "Привет, Вася", "Привет, Гурген!")

with open("text.json", "w", encoding="utf-8") as file:
    json.dump(my_text, file, ensure_ascii=False)

with open("text.json", "r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print(", ".join(loaded_data))
           