class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


n = int(input("Enter number of elements: "))

head = None
tail = None

print("Enter elements:")

for i in range(n):
    value = int(input())

    newNode = Node(value)

    if head is None:
        head = newNode
        tail = newNode
    else:
        tail.next = newNode
        tail = newNode


slow = head
fast = head

while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next

print("Middle node:", slow.data)






class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


head = None
tail = None

ids = [101, 102, 103]

# Insert elements
for value in ids:

    newNode = Node(value)

    if head is None:
        head = newNode
        tail = newNode
    else:
        tail.next = newNode
        newNode.prev = tail
        tail = newNode


# Forward Display
print("Forward Direction:")

temp = head

while temp is not None:
    print(temp.data, end=" <-> ")
    temp = temp.next

print("None")


# Backward Display
print("Backward Direction:")

temp = tail

while temp is not None:
    print(temp.data, end=" <-> ")
    temp = temp.prev

print("None")
