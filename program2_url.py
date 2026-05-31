from urllib.parse import unquote
import pyperclip


def decode_url(encoded_url):
    """
    Перетворює закодоване URL (Punycode/percent-encoding)
    у читабельний формат з кириличними символами.
    """
    decoded = unquote(encoded_url, encoding='utf-8')
    return decoded


def main():
    print("=" * 60)
    print("  ПРОГРАМА 2 — ДЕКОДУВАННЯ ІНТЕРНЕТ-АДРЕС")
    print("=" * 60)

    # Отримуємо посилання від користувача
    print("\n  Введіть закодоване інтернет-посилання:")
    encoded_url = input("  > ").strip()

    if not encoded_url:
        print("  Помилка: посилання не може бути порожнім.")
        return

    # Декодуємо
    decoded_url = decode_url(encoded_url)

    print("\n  Закодоване посилання:")
    print(f"  {encoded_url}")
    print("\n  Декодоване посилання:")
    print(f"  {decoded_url}")

    # Копіюємо в буфер обміну
    try:
        pyperclip.copy(decoded_url)
        print("\n  Декодоване посилання скопійовано в буфер обміну!")
    except Exception as e:
        print(f"\n  Увага: не вдалося скопіювати в буфер обміну: {e}")

    print("=" * 60)


if __name__ == "__main__":
    main()