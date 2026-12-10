class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Creating nodes OUTSIDE the class
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)

# Connecting nodes
n1.next = n2
n2.next = n3
n3.next = None

# Head points to first node
head = n1

# Traversing the linked list
temp = head

while temp is not None:
    print(temp.data)
    temp = temp.next
        
