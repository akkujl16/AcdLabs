class DoublyNode:  # класс узла двусвязного списка
    def __init__(self, data):
        self.data = float(data)
        self.next = None
        self.prev = None  # cсылка на предыдущий элемент

class DoublyLinkedList:  # класс двусвязного списка
    def __init__(self):
        self.head = None

    def append(self, data):  # добавление в конец
        new_node = DoublyNode(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node  # старый последний указывает вперед на новый
        new_node.prev = current  # новый последний указывает назад на старый

    def remove(self, key):  # удаление по значению
        current = self.head
        while current:
            if current.data == key:
                if current.prev:
                    current.prev.next = current.next  # связь предыдущего со следующим
                else:
                    self.head = current.next
                if current.next:  # если после удаляемого есть узел
                    current.next.prev = current.prev  # связь следующего с предыдущим
                print(f"Элемент {key} удален.")
                return
            current = current.next
        print(f"Элемент {key} не найден.")

    def sort(self, ascending=True):  # сортировка пузырьком
        if not self.head or not self.head.next:
            return
        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next:
                condition = (current.data > current.next.data) if ascending else (current.data < current.next.data)
                if condition:
                    current.data, current.next.data = current.next.data, current.data
                    swapped = True
                current = current.next

    def display(self):  # вывод списка со двусторонними стрелками
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" <-> ".join(elements) if elements else "Список пуст")

dll = DoublyLinkedList()
print("Введите вещественные числа (для завершения 'stop'):")
while True:
    val = input("-> ")
    if val.lower() == 'stop' or val == '':
        break
    try:
        dll.append(float(val))
    except ValueError:
        print("Введите корректное вещественное число.")

print("\nИсходный двусвязный список:")
dll.display()

del_val = float(input("\nВведите число для удаления: "))
dll.remove(del_val)
dll.display()

print("\nСортировка по возрастанию:")
dll.sort(ascending=True)
dll.display()
