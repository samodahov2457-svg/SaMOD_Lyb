import os
import random

def play_snake():
    width, height = 20, 10
    snake = [(5, 5), (5, 4), (5, 3)]
    direction = (0, 1)  # Вправо
    food = (random.randint(1, height - 2), random.randint(1, width - 2))
    score = 0

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"=== SaMod ЗМЕЙКА | Счёт: {score} ===")
        print("Управление: W/A/S/D (или Ц/Ф/Ы/В) + Enter | Пустой Enter = шаг вперёд | Q = выход")

        for y in range(height):
            row = ""
            for x in range(width):
                if y == 0 or y == height - 1 or x == 0 or x == width - 1:
                    row += "#"
                elif (y, x) == snake[0]:
                    row += "@"
                elif (y, x) in snake:
                    row += "o"
                elif (y, x) == food:
                    row += "*"
                else:
                    row += " "
            print(row)

        key = input("Твой ход: ").strip().lower()
        if key in ['w', 'ц'] and direction != (1, 0):
            direction = (-1, 0)
        elif key in ['s', 'ы'] and direction != (-1, 0):
            direction = (1, 0)
        elif key in ['a', 'ф'] and direction != (0, 1):
            direction = (0, -1)
        elif key in ['d', 'в'] and direction != (0, -1):
            direction = (0, 1)
        elif key in ['q', 'й']:
            print("Выход из игры.")
            break

        head_y, head_x = snake[0]
        new_head = (head_y + direction[0], head_x + direction[1])

        if (new_head[0] <= 0 or new_head[0] >= height - 1 or
            new_head[1] <= 0 or new_head[1] >= width - 1 or
            new_head in snake):
            print(f"\nИГРА ОКОНЧЕНА! Твой счёт: {score}")
            break

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = (random.randint(1, height - 2), random.randint(1, width - 2))
        else:
            snake.pop()
