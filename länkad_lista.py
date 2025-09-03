class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = None



head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

n = head
while True:
    print(n.value)
    if n.next:
        n = n.next 
    else:
        break