from .info import show_easter_egg

# ==========================================
# 1. СЛОВАРИ И АЛФАВИТЫ
# ==========================================

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"

MORSE_DICT = {
    'а': '.-',   'б': '-...', 'в': '.--',  'г': '--.',  'д': '-..',
    'е': '.',    'ё': '.',    'ж': '...-', 'з': '--..', 'и': '..',
    'й': '.---', 'к': '-.-',  'л': '.-..', 'м': '--',   'н': '-.',
    'о': '---',  'п': '.--.', 'р': '.-.',  'с': '...',  'т': '-',
    'у': '..-',  'ф': '..-.', 'х': '....', 'ц': '-.-.', 'ч': '---.',
    'ш': '----', 'щ': '--.-', 'ъ': '--.--','ы': '-.--', 'ь': '-..-',
    'э': '..-..','ю': '..--', 'я': '.-.-', ' ': '/'
}


# ==========================================
# 2. АЛГОРИТМЫ ШИФРОВАНИЯ
# ==========================================

def _caesar(text, mode, key):
    shift = key if mode == "encrypt" else -key
    result = []
    
    for char in text.lower():
        if char in ALPHABET:
            new_index = (ALPHABET.index(char) + shift) % len(ALPHABET)
            result.append(ALPHABET[new_index])
        else:
            result.append(char)
            
    return "".join(result)


def _atbash(text, mode, key):
    result = []
    
    for char in text.lower():
        if char in ALPHABET:
            mirror_index = len(ALPHABET) - 1 - ALPHABET.index(char)
            result.append(ALPHABET[mirror_index])
        else:
            result.append(char)
            
    return "".join(result)


def _a1z26(text, mode, key):
    if mode == "encrypt":
        parts = [str(ALPHABET.index(c) + 1) if c in ALPHABET else c for c in text.lower()]
        return "-".join(parts)
        
    result = []
    for part in text.split("-"):
        if part.isdigit() and 1 <= int(part) <= len(ALPHABET):
            result.append(ALPHABET[int(part) - 1])
        else:
            result.append(part)
    return "".join(result)


def _morse(text, mode, key):
    if mode == "encrypt":
        return " ".join(MORSE_DICT.get(c, c) for c in text.lower())
        
    reverse_morse = {code: char for char, code in MORSE_DICT.items()}
    return "".join(reverse_morse.get(code, code) for code in text.split(" "))


def _reverse(text, mode, key):
    return text[::-1]


# ==========================================
# 3. РЕЕСТР ШИФРОВ И ГЛАВНЫЙ КЛАСС
# ==========================================

ENGINES = {
    "цезарь": _caesar,
    "атбаш":  _atbash,
    "цифры":  _a1z26,
    "морзе":  _morse,
    "реверс": _reverse,
}


class Cipher:
    def __init__(self):
        self._mode   = "encrypt"
        self._type   = "цезарь"
        self._key    = 3
        self._text   = ""
        self._upper  = False
        self._blocks = False

    def mode(self, value):
        self._mode = "decrypt" if value.lower() in ["дешифрация", "decrypt"] else "encrypt"
        return self

    def cipher(self, name):
        self._type = name.lower()
        return self

    def key(self, value):
        self._key = value
        return self

    def text(self, value):
        self._text = value
        return self

    def customize(self, upper=False, blocks=False):
        self._upper = upper
        self._blocks = blocks
        return self

    def run(self):
        # Секретная пасхалка
        if self._text.strip().lower() == "samod":
            show_easter_egg()
            return "Пасхалка активирована!"

        # Поиск нужного шифра
        engine = ENGINES.get(self._type)
        if not engine:
            available = ", ".join(ENGINES.keys())
            return f"Ошибка: шифр '{self._type}' не найден. Доступны: {available}"

        # Шифрование
        result = engine(self._text, self._mode, self._key)

        # Кастомизация результата
        if self._upper:
            result = result.upper()
            
        if self._blocks:
            clean = result.replace(" ", "")
            result = " ".join(clean[i:i+5] for i in range(0, len(clean), 5))

        return result
