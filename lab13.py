import re

class HashTableLinearProbing:
    def __init__(self, size):  # конструктор класса, размер таблицы
        self.size = size
        self.table = [None] * size

    def _hash_function(self, key):  # полиномиальная хеш-функция и вычисления индекса ячейки для переданного слова
        hash_val = 0
        p = 31  # простое число-множитель для равномерного распределения хешей
        for char in key:  # перебор букв в слове
            hash_val = (hash_val * p + ord(char)) % self.size
        return hash_val

    def insert(self, key):  # обьявления нового слова
        index = self._hash_function(key)  # первичный индекс для слова
        start_index = index  # начальный индекс, чтобы отследить полный круг по таблице

        while self.table[index] is not None:  # поиск свободной ячейки
            if self.table[index] == key:
                return
            index = (index + 1) % self.size  # сдвиг на одну ячейку вправо
            if index == start_index:
                print(f"Таблица переполнена. Слово '{key}' не добавлено.")
                return

        self.table[index] = key

    def save_to_file(self, filename):  # сохранение готовой таблицы в текстовый файл
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Индекс | Слово\n")
            for i, item in enumerate(self.table):
                val = item if item is not None else "[Пусто]"
                f.write(f"{i:<6} | {val}\n")  # выравнивание индекса по левому краю


def read_words_from_file(filename):  # чтение и очистка слов из исходного файла
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read().lower()
    words = re.findall(r'[a-zа-яё]+', text)  # извлечение всех слов на английском и русском языках, отбрасывание знаков препинания
    return words

input_file = "input.txt"
output_file = "output_lab13.txt"

try:
    words = read_words_from_file(input_file)
    unique_words_count = len(set(words))  # количество уникальных слов с помощью множества set
        
    table_size = max(10, int(unique_words_count * 1.5))  # размер таблицы с запасом в 50%
        
    ht = HashTableLinearProbing(table_size)  # объект хеш-таблицы нужного размера
    for word in words:
        ht.insert(word)

    ht.save_to_file(output_file)
    print(f"Хеш-таблица сохранена в '{output_file}'.")
except FileNotFoundError:  # входной файл отсутствует в папке
    print(f"Файл '{input_file}' не найден")
