class Node:  # класс одного элемента (узла) списка
    def __init__(self, data):
        self.data = float(data)
        self.next = None

class SinglyLinkedList:  # класс односвязного списка
    def __init__(self):
        self.head = None

    def append(self, data):  # добавление элемента в конец
        new_node = Node(data)
        if not self.head:
            self.head = new_node  # новый узел становится первым
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node  # привязывание нового узла в конец списка

    def remove(self, key):  # удаление элемента по значению
        current = self.head
        prev = None  # предыдущий узел
        while current:
            if current.data == key:
                if prev:  # если удаление не первого элемента
                    prev.next = current.next # перекидывание ссылки через удаляемый узел
                else:  
                    self.head = current.next
                print(f"Элемент {key} удален.")
                return
            prev = current  # текущий узел как предыдущий
            current = current.next
        print(f"Элемент {key} не найден.")

    def sort(self, ascending=True):  # сортировка пузырьком
        if not self.head or not self.head.next:  # элементов 0 или 1, сортировать нечего
            return
        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:  # сравнивание каждого узла со следующим
                if ascending == True:
                    condition = current.data > current.next.data
                else:
                    condition = current.data < current.next.data
                if condition:  # порядок нарушен
                    current.data, current.next.data = current.next.data, current.data  # изменение значения узлов местами
                    swapped = True
                current = current.next

    def display(self):  # вывод списка в консоль
        elements = []
        current = self.head
        while current:  # все значения в обычный список для красивого вывода
            elements.append(str(current.data))
            current = current.next
        print(" <-> ".join(elements) if elements else "Список пуст")

sll = SinglyLinkedList()
print("Введите вещественные числа (для завершения 'stop'):")
while True:  # цикл ввода произвольного количества элементов N
    val = input("-> ")
    if val.lower() == 'stop' or val == '':
        break
    try:
        sll.append(float(val))
    except ValueError:
        print("Введите корректное вещественное число.")

print("\nИсходный односвязный список:")
sll.display()

del_val = float(input("\nВведите число для удаления: "))
sll.remove(del_val)
sll.display()

print("\nСортировка по возрастанию:")
sll.sort(ascending=True)
sll.display()
