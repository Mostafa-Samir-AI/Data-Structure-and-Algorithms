
# class node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # insertion (at beginning) || same logic as Bubble sort 
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head  
        self.head = new_node        

    '''
    - [11,12,13] --> insert at the begin 10
    new_node = 10 
    new_node.next = self.head = 11
    class_head = new_node = 10 
    '''

    # deletion
    def append(self, data):
        new_node = Node(data)

        if self.head is None:       # empty list — new node becomes head
            self.head = new_node
            return

        last_node = self.head
        while last_node.next is not None:   # stop when .next is None
            last_node = last_node.next

        last_node.next = new_node

    # Insert at Index 
    def insert_at_index(self, index, data):

        # Edge case 1 — negative index
        if index < 0:
            print("he index is out of my range ")
            return

        # Edge case 2 — insert at the very beginning
        if index == 0:
            self.insert_at_beginning(data)
            return

        # Edge case 3 — check if index exceeds list length
        length = 0
        temp = self.head
        while temp is not None:
            length += 1
            temp = temp.next

        if index > length:
            print("Index out of range")
            return

        # Walk to the node just before the target position
        new_node = Node(data)
        current = self.head
        counter = 0

        while counter < index - 1:
            current = current.next
            counter += 1

        # Splice new node in — order is critical
        new_node.next = current.next
        current.next  = new_node

    # Get at Index
    def get_at_index(self, index):
        current = self.head
        counter = 0

        while current is not None:
            if counter == index:
                return current.data
            current = current.next
            counter += 1

        print("Index out of range")
        return None

    # Remove at Index 
    def remove_at_index(self, index):
        if self.head is None:
            print("List is empty")
            return

        # Remove the head node
        if index == 0:
            self.head = self.head.next
            return

        current = self.head
        counter = 0

        while current.next is not None:
            if counter == index - 1:        # stop one node before target
                current.next = current.next.next    # skip over target
                return
            current = current.next
            counter += 1

        print("Index out of range")

    # Clear 
    def clear(self):
        self.head = None    # every node loses its reference — GC does the rest

    # Display 
    def display(self):
        if self.head is None:
            print("None")
            return

        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# test || created by claude 
ll = LinkedList()

ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.append(50)
print("Initial list      :", end=" "); ll.display()

ll.insert_at_beginning(5)
print("After insert at 0 :", end=" "); ll.display()

ll.insert_at_index(3, 25)
print("After insert at 3 :", end=" "); ll.display()

print("Node at index 4   :", ll.get_at_index(4))

ll.remove_at_index(3)
print("After remove at 3 :", end=" "); ll.display()

ll.clear()
print("After clear       :", end=" "); ll.display()
