class Cipher:
    def __init__(self):
        # Настройки по умолчанию
        self._mode = "encrypt"      # encrypt (шифрация) или decrypt (дешифрация)
        self._cipher_type = "caesar"
        self._key = 3
        self._text = ""
        self._custom_upper = False  # Пример твоей "кастомизации" (всё капсом)

    def mode(self, value):
        # Принимает "шифрация" или "дешифрация"
        if value.lower() in ["шифрация", "encrypt"]:
            self._mode = "encrypt"
        elif value.lower() in ["дешифрация", "decrypt"]:
            self._mode = "decrypt"
        return self  # Возвращаем self, чтобы можно было писать методы цепочкой через точку

    def cipher(self, name):
        self._cipher_type = name.lower()
        return self

    def key(self, value):
        self._key = value
        return self

    def text(self, value):
        self._text = value
        return self

    def customize(self, upper=False):
        self._custom_upper = upper
        return self

    # --- ДАЛЬШЕ ИДУТ САМИ ШИФРЫ (ДОПИШИ СВОИ ПО АНАЛОГИИ) ---

    def _caesar(self, text, shift):
        alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        if self._mode == "decrypt":
            shift = -shift
        res = ""
        for char in text.lower():
            if char in alphabet:
                idx = (alphabet.index(char) + shift) % len(alphabet)
                res += alphabet[idx]
            else:
                res += char
        return res

    def _atbash(self, text):
        alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        res = ""
        for char in text.lower():
            if char in alphabet:
                idx = len(alphabet) - 1 - alphabet.index(char)
                res += alphabet[idx]
            else:
                res += char
        return res

    # СЮДА ДОПИШИ СВОЙ ШИФР (например, def _morse(self, text): или _reverse)
    # ...

    def run(self):
        # Диспетчер: выбирает нужный шифр
        if self._cipher_type in ["цезарь", "caesar"]:
            result = self._caesar(self._text, self._key)
        elif self._cipher_type in ["атбаш", "atbash"]:
            result = self._atbash(self._text)
        # СЮДА ДОБАВЬ elif для своего нового шифра!
        else:
            return "Ошибка: неизвестный шифр"

        # Применяем кастомизацию в конце
        if self._custom_upper:
            result = result.upper()
        return result
