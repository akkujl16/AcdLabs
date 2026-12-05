import re

class Node:  # класс узла односвязного списка (элемент цепочки)
    def __init__(self, key):
        self.key = key
        self.next = None  # ссылка на следующий узел в цепочке

class HashTableChaining:  # класс хеш-таблицы с методом цепочек
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def _hash_function(self, key):  # полиномиальная хеш-функция
        hash_val = 0
        p = 31
        for char in key:
            hash_val = (hash_val * p + ord(char)) % self.size
        return hash_val

    def insert(self, key):  # метод вставки слова в таблицу
        index = self._hash_function(key)  # индекс ячейки для слова
        head = self.table[index]  # первый узел (голову) цепочки в этой ячейке

        if head is None:
            self.table[index] = Node(key)  # первый узел со словом и запись его в ячейку
            return

        current = head  # временный указатель на начало существующей цепочки (коллизия)
        while True:  # цикл для прохода по всем узлам цепочки
            if current.key == key:
                return
            if current.next is None:
                break
            current = current.next  # переход к следующему узлу в цепочке

        current.next = Node(key)  # новый узел со словом и прикрепление его в конец цепочки

    def save_to_file(self, filename):  # метод записи таблицы в файл
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Индекс | Слова\n")
            f.write("-" * 45 + "\n")
            for i in range(self.size):  # все индексы массива от 0 до size - 1
                current = self.table[i]  # первый узел текущей ячейки
                if current is None:
                    f.write(f"{i:<6} | [Пусто]\n") 
                else:
                    chain = []  # временный список для сбора всех слов из цепочки
                    while current is not None:
                        chain.append(current.key)
                        current = current.next
                    f.write(f"{i:<6} | {' - '.join(chain)}\n")

def read_words_from_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read().lower()
    words = re.findall(r'[a-zа-яё]+', text)
    return words

input_file = "input.txt"
output_file = "output_lab14.txt"
try:
    words = read_words_from_file(input_file)
    table_size = max(10, len(set(words)))  # размер таблицы равный числу уникальных слов
    ht = HashTableChaining(table_size)
    for word in words:
        ht.insert(word)
    ht.save_to_file(output_file)
    print(f"Хеш-таблица сохранена в '{output_file}'.")
except FileNotFoundError:
    print(f"Файл '{input_file}' не найден.")
