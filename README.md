import SaMod

def pause(step_name):
    input(f"\n>>> Нажми Enter, чтобы показать: {step_name}...")
    print("=" * 50)

print("ДЕМОНСТРАЦИЯ БИБЛИОТЕКИ SaMod v1.1.0")
print("=" * 50)

# 1. История обновлений
SaMod.updates()

# 2. Шифратор и дешифратор (v1.0)
pause("Шифрование разными алгоритмами")
text = "Информатика топ"

c1 = SaMod.Cipher().mode("шифрация").cipher("цезарь").key(3).text(text).run()
c2 = SaMod.Cipher().mode("шифрация").cipher("морзе").text(text).run()
c3 = SaMod.Cipher().mode("шифрация").cipher("цифры").text(text).run()
c4 = SaMod.Cipher().mode("шифрация").cipher("атбаш").text(text).customize(upper=True, blocks=True).run()

print(f"Исходный текст: {text}\n")
print(f"1. Цезарь (+3):  {c1}")
print(f"2. Морзе:        {c2}")
print(f"3. Цифры A1Z26:  {c3}")
print(f"4. Атбаш (капс + блоки): {c4}")

# Проверка обратной расшифровки
decoded = SaMod.Cipher().mode("дешифрация").cipher("цезарь").key(3).text(c1).run()
print(f"\nОбратная расшифровка Цезаря: {decoded}")

# 3. Сравнение со старой версией 0.1
pause("Обратную совместимость (старая версия v0.1)")
old_res = SaMod.v0_1.Cipher().mode("шифрация").cipher("цезарь").key(2).text("Привет из прошлого").run()
print("Ответ старого движка v0.1:", old_res)

# 4. Анализатор текста
pause("Анализатор текста")
sample = "Программирование развивает логику и алгоритмическое мышление"
print(f"Текст: '{sample}'\n")
SaMod.analyze(sample)

# 5. Обе пасхалки
pause("Секретные пасхалки (ASCII-арты)")
SaMod.secret()
SaMod.miku()

# 6. Интерактивный тренажёр
pause("Интерактивный тренажёр (5 заданий)")
SaMod.trainer()

# 7. Игра Змейка под финал
pause("Консольную мини-игру 'Змейка'")
SaMod.snake()

print("\n=== ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА! СПАСИБО ЗА ВНИМАНИЕ! ===")
