import base64

def encode_base64(text):
    return base64.b64encode(text.encode()).decode()

def decode_base64(encoded):
    try:
        return base64.b64decode(encoded).decode()
    except:
        return None

def main():
    print("Кодировщик Base64")
    print("1. Кодировать в Base64")
    print("2. Декодировать из Base64")
    choice = input("Выберите действие (1 или 2): ").strip()

    if choice not in ["1", "2"]:
        print("Неверный выбор.")
        return

    text = input("Введите текст: ").strip()
    if not text:
        print("Ошибка: Текст не может быть пустым.")
        return

    if choice == "1":
        result = encode_base64(text)
        print(f"Закодированный текст: {result}")
    else:
        result = decode_base64(text)
        if result:
            print(f"Декодированный текст: {result}")
        else:
            print("Ошибка: Неверный формат Base64.")

if __name__ == "__main__":
    main()
