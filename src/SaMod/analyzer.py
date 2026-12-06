def analyze(text):
    total_chars = len(text)
    no_spaces = len(text.replace(" ", ""))
    words = len(text.split())

    print(f"Слов: {words}")
    print(f"Символов всего: {total_chars}")
    print(f"Символов без пробелов: {no_spaces}")

    return {"words": words, "chars": total_chars, "no_spaces": no_spaces}
