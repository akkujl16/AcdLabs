class CircularNode:  # класс узла циклического списка
    def __init__(self, data):
        self.data = float(data)
        self.next = None

class CircularLinkedList:  # класс циклического списка
    def __init__(self):
        self.head = None

    def append(self, data):  # добавление элемента в конец списка
        new_node = CircularNode(data)
        if not self.head:  # пустой список
            self.head = new_node
            new_node.next = self.head  # замыкание единственного элемента на себя
            return
        current = self.head
        while current.next != self.head:  # поиск последнего элемента
            current = current.next
        current.next = new_node  # привязка нового узла к концу
        new_node.next = self.head  # замыкание последнего элемента на голову

    def remove(self, key):  # удаление элемента по значению
        if not self.head:
            print("Список пуст.")
            return

        current = self.head
        prev = None

        while True:  # обход элементов кольца
            if current.data == key:
                if current == self.head and current.next == self.head:  # единственный элемент в списке
                    self.head = None  # очистка списка
                elif current == self.head:  # удаление головы списка
                    last = self.head
                    while last.next != self.head:  # поиск последнего элемента
                        last = last.next
                    self.head = current.next  # сдвиг головы на второй элемент
                    last.next = self.head  # привязка хвоста к новой голове
                else:  # удаление элемента из середины или конца
                    prev.next = current.next  # переброс ссылки через удаляемый узел
                print(f"Элемент {key} удален.")
                return

            prev = current
            current = current.next
            if current == self.head:  # завершение полного круга
                break

        print(f"Элемент {key} не найден.")

    def sort(self, ascending=True):  # сортировка пузырьком
        if not self.head or self.head.next == self.head:  # выход при отсутствии пары элементов
            return
        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next != self.head:  # проход до последнего элемента
                condition = (current.data > current.next.data) if ascending else (current.data < current.next.data)
                if condition:
                    current.data, current.next.data = current.next.data, current.data  # обмен значений соседних узлов
                    swapped = True
                current = current.next

    def display(self):  # вывод списка на экран
        if not self.head:
            print("Список пуст")
            return
        elements = []
        current = self.head
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.head:  # остановка после полного оборота
                break
        print(" -> ".join(elements) + " -> (в начало)")

cll = CircularLinkedList()
print("Введите вещественные числа (для завершения  'stop'):")
while True:
    val = input("-> ")
    if val.lower() == 'stop' or val == '':
        break
    try:
        cll.append(float(val))
    except ValueError:
        print("Введите корректное вещественное число.")

print("\nИсходный циклический список:")
cll.display()

del_val = float(input("\nВведите число для удаления: "))
cll.remove(del_val)
cll.display()

print("\nСортировка по возрастанию:")
cll.sort(ascending=True)
cll.display()
