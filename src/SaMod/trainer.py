import random

def start_trainer():
    words = [
        "алгоритм", "программа", "байт", "сервер", "пайтон", "шифр", "матрица",
        "процессор", "память", "интернет", "браузер", "клавиатура", "монитор",
        "файл", "папка", "система", "код", "данные", "массив", "цикл", "функция",
        "переменная", "логика", "бит", "пиксель", "вирус", "пароль", "сеть"
    ]
    alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    score = 0
    rounds = 5
    
    print(f"=== ТРЕНАЖЁР ШИФРОВАНИЯ ({rounds} заданий) ===")
    
    for i in range(1, rounds + 1):
        word = random.choice(words)
        mode = random.choice(["цезарь", "атбаш"])
        print(f"\n--- Задание {i} из {rounds} ---")
        
        if mode == "цезарь":
            shift = random.randint(1, 5)
            print(f"Зашифруй слово '{word}' шифром Цезаря (сдвиг +{shift})")
            correct = "".join(alphabet[(alphabet.index(c) + shift) % len(alphabet)] for c in word)
        else:
            print(f"Зашифруй слово '{word}' шифром Атбаш (зеркальный алфавит)")
            correct = "".join(alphabet[len(alphabet) - 1 - alphabet.index(c)] for c in word)

        answer = input("Твой ответ: ").strip().lower()
        
        if answer == correct:
            print("Верно! +1 балл")
            score += 1
        else:
            print(f"Ошибка! Правильный ответ: {correct}")
            
    print(f"\n=== ИТОГ: {score} из {rounds} ===")
