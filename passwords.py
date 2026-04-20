import secrets
import string

# КОНСТАНТЫ
# Исключаем символы, которые легко перепутать:
# i, I, l, L, 1, | - похожи визуально
# o, O, 0 - похожи визуально
# `, ' - могут вызвать проблемы в некоторых системах

LOWERCASE = "abcdefghjkmnpqrstuvwxyz"      # исключены: i, l, o
UPPERCASE = "ABCDEFGHJKMNPQRSTUVWXYZ"      # исключены: I, L, O
DIGITS = "23456789"                         # исключены: 0, 1
SYMBOLS = "!@#$%^&*_-+=:;?.,"              # исключены: `, ', ", |, /, \

# ФУНКЦИИ

def has_required_chars(password, use_symbols=False):
    """
    Проверяет, содержит ли пароль хотя бы по одному символу
    из каждой обязательной категории.
    
    Аргументы:
        password (str): проверяемый пароль
        use_symbols (bool): должны ли присутствовать спецсимволы
    
    Возвращает:
        bool: True если пароль соответствует требованиям, иначе False
    """
    has_lower = any(c in LOWERCASE for c in password)
    has_upper = any(c in UPPERCASE for c in password)
    has_digit = any(c in DIGITS for c in password)
    
    if use_symbols:
        has_symbol = any(c in SYMBOLS for c in password)
        return has_lower and has_upper and has_digit and has_symbol
    else:
        return has_lower and has_upper and has_digit


def generate_single_password(length, use_symbols=False, max_attempts=1000):
    """
    Генерирует один пароль, гарантированно содержащий символы
    из всех необходимых категорий.
    
    Аргументы:
        length (int): желаемая длина пароля
        use_symbols (bool): включать ли спецсимволы
        max_attempts (int): максимальное число попыток генерации
    
    Возвращает:
        str: сгенерированный пароль
    
    Исключения:
        ValueError: если за max_attempts не удалось сгенерировать
                   пароль с нужными требованиями
    """
    # Формируем полный алфавит
    alphabet = LOWERCASE + UPPERCASE + DIGITS
    if use_symbols:
        alphabet += SYMBOLS
    
    attempts = 0
    while attempts < max_attempts:
        # Генерация пароля с использованием secrets для криптостойкости
        password = ''.join(secrets.choice(alphabet) for _ in range(length))
        
        # Проверка требований
        if has_required_chars(password, use_symbols):
            return password
        
        attempts += 1
    
    # Если за 1000 попыток не получилось — что-то не так с параметрами
    raise ValueError(
        f"Не удалось сгенерировать пароль длины {length} "
        f"за {max_attempts} попыток. Увеличьте длину или упростите требования."
    )


def generate_passwords(count, length, use_symbols=False):
    """
    Генерирует список паролей.
    
    Аргументы:
        count (int): количество паролей
        length (int): длина каждого пароля
        use_symbols (bool): включать ли спецсимволы
    
    Возвращает:
        list: список сгенерированных паролей
    """
    passwords = []
    for i in range(count):
        password = generate_single_password(length, use_symbols)
        passwords.append(password)
    return passwords


def get_positive_int(prompt, min_value=1):
    """
    Запрашивает у пользователя целое положительное число.
    
    Аргументы:
        prompt (str): текст приглашения для ввода
        min_value (int): минимальное допустимое значение
    
    Возвращает:
        int: введенное пользователем число
    """
    while True:
        try:
            value = int(input(prompt))
            if value >= min_value:
                return value
            print(f"Число должно быть не меньше {min_value}!")
        except ValueError:
            print("Введите целое число!")


def get_yes_no(prompt):
    """
    Запрашивает у пользователя ответ да/нет.
    
    Аргументы:
        prompt (str): текст вопроса
    
    Возвращает:
        bool: True если ответ "да", False если "нет"
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in ['y', 'yes', 'да', 'д', '1']:
            return True
        elif answer in ['n', 'no', 'нет', 'н', '0']:
            return False
        else:
            print("Пожалуйста, введите 'y' (да) или 'n' (нет)")


def display_passwords(passwords):
    """
    Красиво выводит список паролей в консоль.
    
    Аргументы:
        passwords (list): список паролей для отображения
    """
    if not passwords:
        return
    
    max_len = max(len(p) for p in passwords)
    line_width = max_len + 8
    
    print("=" * line_width)
    print("ВАШИ ПАРОЛИ")
    print("=" * line_width)
    
    for i, password in enumerate(passwords, 1):
        print(f"  {i:2d}.  {password}")
    
    print("=" * line_width)
    print("Сохраните пароли в надежном месте!\n")


def calculate_strength(length, use_symbols):
    """
    Оценивает примерную стойкость пароля.
    
    Аргументы:
        length (int): длина пароля
        use_symbols (bool): используются ли спецсимволы
    
    Возвращает:
        str: текстовая оценка стойкости
    """
    alphabet_size = len(LOWERCASE + UPPERCASE + DIGITS)
    if use_symbols:
        alphabet_size += len(SYMBOLS)
    
    combinations = alphabet_size ** length
    
    if combinations < 10**8:
        return "СЛАБЫЙ (рекомендуется увеличить длину)"
    elif combinations < 10**12:
        return "СРЕДНИЙ"
    elif combinations < 10**16:
        return "ХОРОШИЙ"
    else:
        return "ОТЛИЧНЫЙ"


# ГЛАВНАЯ ФУНКЦИЯ

def main():
    """
    Главная функция программы. Управляет диалогом с пользователем.
    """
    print("ГЕНЕРАТОР БЕЗОПАСНЫХ ПАРОЛЕЙ\n")
    
    print("Информация:")
    print("Пароли генерируются КРИПТОГРАФИЧЕСКИ СТОЙКИМ методом")
    print("Исключены визуально похожие символы (i/l/1, o/0, I/l)")
    print("Каждый пароль содержит буквы обоих регистров и цифры\n")
    
    # Получение параметров от пользователя
    count = get_positive_int("Сколько паролей сгенерировать? ", min_value=1)
    
    min_length = 6 if count > 0 else 1  # минимальная длина для надежности
    length = get_positive_int(
        f"Длина пароля (минимум {min_length}): ",
        min_value=min_length
    )
    
    use_symbols = get_yes_no("Включать специальные символы? (y/n): ")
    
    # Показываем оценку стойкости
    strength = calculate_strength(length, use_symbols)
    print(f"\n Оценка стойкости пароля: {strength}\n")
    
    # Генерация паролей
    try:
        passwords = generate_passwords(count, length, use_symbols)

        display_passwords(passwords)
        
        # Дополнительная проверка на разнообразие
        unique_passwords = set(passwords)
        if len(unique_passwords) < len(passwords):
            print("Внимание: среди паролей есть одинаковые!")
            print("Это нормально при малой длине, но лучше увеличить длину.\n")
            
    except ValueError as e:
        print(f"\n Ошибка генерации: {e}")
        print("Попробуйте изменить параметры.\n")
        return
    
    # Предложение сохранить в файл
    save_to_file = get_yes_no("Сохранить пароли в текстовый файл? (y/n): ")
    if save_to_file:
        try:
            filename = "passwords.txt"
            with open(filename, "w", encoding="utf-8") as f:
                f.write("Сгенерированные пароли\n")
                f.write("=" * 40 + "\n")
                f.write(f"Количество: {count}\n")
                f.write(f"Длина: {length}\n")
                f.write(f"Спецсимволы: {'да' if use_symbols else 'нет'}\n")
                f.write("=" * 40 + "\n\n")
                for i, pwd in enumerate(passwords, 1):
                    f.write(f"{i}. {pwd}\n")
            print(f"Пароли сохранены в файл '{filename}'\n")
        except Exception as e:
            print(f"Не удалось сохранить файл: {e}\n")
    
    print("Программа завершена. Хорошего дня!\n")


# ТОЧКА ВХОДА

if __name__ == "__main__":
    main()