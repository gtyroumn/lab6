import re

# ─── Функція сортування ───────────────────────────────────────────
def ukrainian_sort_key(word):
    """
    Ключ сортування: спочатку українські слова (за укр. алфавітом),
    потім латинські (за лат. алфавітом). Регістр ігнорується.
    """
    ukr_alphabet = 'аабвгґдеєжзиіїйклмнопрстуфхцчшщьюя'

    first_char = word[0].lower()

    # Перевіряємо чи перший символ є українською літерою
    if first_char in ukr_alphabet:
        # Українське слово — пріоритет 0
        return (0, ''.join(
            chr(ukr_alphabet.index(c) + 1) if c in ukr_alphabet else c
            for c in word.lower()
        ))
    else:
        # Латинське слово — пріоритет 1
        return (1, word.lower())


def sort_text(words):
    """Сортує список слів за правилами: спочатку укр., потім лат."""
    return sorted(words, key=ukrainian_sort_key)


# ─── Головна програма ─────────────────────────────────────────────
def main():
    # Читання тексту з файлу
    filename = "text.txt"
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Помилка: файл '{filename}' не знайдено.")
        return

    print("=" * 60)
    print("  ПРОГРАМА 1 — ПРАВИЛЬНЕ СОРТУВАННЯ")
    print("=" * 60)
    print("\n  Вхідний текст:")
    print("-" * 60)
    print(text)

    # Витягуємо всі слова (тільки літери та апострофи)
    words = re.findall(r"[а-яА-ЯіІїЇєЄґҐa-zA-Z']+", text)

    print("-" * 60)
    print(f"\n  Вхідний список слів ({len(words)} слів):")
    print(words)

    # Сортування
    sorted_words = sort_text(words)

    print(f"\n  Відсортований список:")
    print(sorted_words)
    print("=" * 60)


if __name__ == "__main__":
    main()