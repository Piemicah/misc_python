class Node:
    """
    Class that holds references to the next and previous nodes

    """

    def __init__(self, p, v, n):
        self.prev: Node = p
        self.value: int = v
        self.next: Node = n


class DoublyLinked:
    def __init__(self):
        self.head: Node = None
        self.tail: Node = None

    def isEmpty(self):
        """Checks if the list is empty"""
        return self.head == None

    def append(self, v):
        """Attaches a value to the end of the list"""
        newTail = Node(None, v, None)
        if self.isEmpty():
            self.head = self.tail = newTail
        else:
            self.tail.next = newTail
            newTail.prev = self.tail
            self.tail = newTail

    def push(self, v):
        newHead = Node(None, v, None)
        if self.isEmpty():
            self.head = self.tail = newHead
        else:
            newHead.next = self.head
            self.head.prev = newHead
            self.head = newHead

    def removeLeft(self):
        if self.isEmpty():
            return
        newHead = self.head.next
        newHead.prev = None
        self.head = newHead

    def removeRight(self):
        if self.isEmpty():
            return
        newTail = self.tail.prev
        newTail.next = None
        self.tail = newTail

    def display(self):
        if self.isEmpty():
            print("empty")
            return
        h = self.head
        while h != None:
            print(h.value, end="<-->")
            h = h.next
        print()


a = DoublyLinked()
a.display()
for i in range(1, 11):
    a.append(i)
a.display()

a.push(-9)
a.display()

a.removeLeft()
a.display()

a.removeRight()
a.display()
