class Node:
    def __init__(self, v: int, n):
        self.value = v
        self.next: Node = n


class LinkedList:
    def __init__(self):
        self.head: Node = None
        self.tail: Node = None

    def isEmpty(self):
        return self.head == None

    def addBack(self, v):
        n = Node(v, None)
        if self.isEmpty():
            self.head = self.tail = n
        else:
            self.tail.next = n
            # n.next = None
            self.tail = n

    def addFront(self, v):
        n = Node(v, Node)
        if self.isEmpty():
            self.head = self.tail = n
        else:
            n.next = self.head
            self.head = n

    def removeBack(self):
        if self.isEmpty():
            return
        second_to_the_last = self.head
        while second_to_the_last.next != self.tail:
            second_to_the_last = second_to_the_last.next
        second_to_the_last.next = None
        self.tail = second_to_the_last

    def removeFront(self):
        if self.isEmpty():
            return
        newHead = self.head.next
        self.head = newHead

    def size(self):
        if self.isEmpty():
            return 0
        count = 0
        h = self.head
        while h != None:
            count += 1
            h = h.next
        return count

    def clear(self):
        while not self.isEmpty():
            self.removeFront()

    def display(self):
        if self.isEmpty():
            print("empty")
            return
        h = self.head
        while h != None:
            print(h.value, end="-->")
            h = h.next
        print()
