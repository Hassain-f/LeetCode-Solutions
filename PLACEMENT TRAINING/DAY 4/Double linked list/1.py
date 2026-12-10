class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


# Creating nodes
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

# Connecting nodes
n1.next = n2
n2.prev = n1

n2.next = n3
n3.prev = n2

# Head
head = n1

# Display linked list
temp = head

while temp is not None:
    print(temp.data)
    temp = temp.next
