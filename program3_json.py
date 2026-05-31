import json
import os

# ─── Словник з даними студентів ───────────────────────────────────
students = {
    "Ткалич":     ["Євген",    "Максимович",  2006],
    "Коваленко":  ["Олексій",  "Іванович",     2004],
    "Бойко":      ["Марія",    "Петрівна",     2003],
    "Шевченко":   ["Тарас",    "Григорович",   2002],
    "Мельник":    ["Оксана",   "Василівна",    2005],
    "Кравченко":  ["Ігор",     "Миколайович",  2004],
    "Савченко":   ["Наталія",  "Андріївна",    2003],
    "Лисенко":    ["Дмитро",   "Сергійович",   2002],
    "Гриценко":   ["Ірина",    "Олегівна",     2005],
    "Поліщук":    ["Віктор",   "Михайлович",   2004],
}

JSON_FILE = "students.json"


def write_json(data, filename):
    """Записує словник у JSON файл з кодуванням UTF-8."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"  Дані успішно записано у файл: {filename}")


def read_json(filename):
    """Читає JSON файл з кодуванням UTF-8."""
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


def main():
    print("=" * 60)
    print("  ПРОГРАМА 3 — РОБОТА З JSON (КИРИЛИЦЯ)")
    print("=" * 60)

    # Запис у JSON
    print("\n  Записуємо дані у JSON файл...")
    write_json(students, JSON_FILE)

    # Читання з JSON
    print(f"\n  Читаємо дані з файлу: {JSON_FILE}")
    loaded_data = read_json(JSON_FILE)

    # Виведення на екран
    print("\n  Вміст файлу:")
    print("-" * 60)
    header = f"  {'Прізвище':<15} {'Імя':<12} {'По батькові':<18} {'Рік'}"
    print(header)
    print("-" * 60)
    for surname, info in loaded_data.items():
        name, patronymic, year = info
        print(f"  {surname:<15} {name:<12} {patronymic:<18} {year}")
    print("=" * 60)

    # Показуємо вміст JSON файлу
    print(f"\n  Вміст JSON файлу ({JSON_FILE}):")
    print("-" * 60)
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        print(f.read())
    print("=" * 60)


if __name__ == "__main__":
    main()