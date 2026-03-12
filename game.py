import random


CHOICES = ("камень", "ножницы", "бумага")
WIN_MAP = {
    ("камень", "ножницы"),
    ("ножницы", "бумага"),
    ("бумага", "камень"),
}


def normalize_choice(text: str) -> str | None:
    t = text.strip().lower()
    if not t:
        return None

    aliases = {
        "к": "камень",
        "камень": "камень",
        "н": "ножницы",
        "ножницы": "ножницы",
        "б": "бумага",
        "бумага": "бумага",
    }
    return aliases.get(t)


def round_result(user: str, computer: str) -> str:
    if user == computer:
        return "Ничья!"
    if (user, computer) in WIN_MAP:
        return "Вы победили!"
    return "Компьютер победил!"


def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in {"y", "yes", "д", "да"}:
            return True
        if answer in {"n", "no", "н", "нет"}:
            return False
        print("Введите 'да' или 'нет'.")


def main() -> None:
    print("Игра: Камень, ножницы, бумага")
    print("Ввод: камень/ножницы/бумага (можно: к/н/б)")

    while True:
        user_choice: str | None = None
        while user_choice is None:
            raw = input("Ваш выбор: ")
            user_choice = normalize_choice(raw)
            if user_choice is None:
                print("Неверный ввод. Попробуйте ещё раз (камень/ножницы/бумага или к/н/б).")

        computer_choice = random.choice(CHOICES)
        print(f"Компьютер выбрал: {computer_choice}")
        print(round_result(user_choice, computer_choice))

        if not ask_yes_no("Сыграть ещё раз? (да/нет): "):
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    main()

