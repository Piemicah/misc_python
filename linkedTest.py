from linkedList import LinkedList

a = LinkedList()
a.display()
print(f"size={a.size()}")
for i in range(1, 11):
    a.addBack(i)
a.display()
print(f"size={a.size()}")
a.addFront(-7)
a.display()
print(f"size={a.size()}")
a.removeFront()
a.removeFront()
a.display()
print(f"size={a.size()}")

a.removeBack()
a.display()
print(f"size={a.size()}")
a.clear()
a.display()
print(f"size={a.size()}")
