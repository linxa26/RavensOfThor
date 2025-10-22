import json


def save_dict(filename, d):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def load_dict(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def add(filename, d, key, value):
    d[key] = value
    save_dict(filename, d)
    return f"{key} добавлен со значением {value}"


def del_nam(filename, d, key):
    if key in d:
        del d[key]
        save_dict(filename, d)
        return "Задача удалена"
    else:
        return "Такой задачи нет"
