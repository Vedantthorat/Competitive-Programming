class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insertatbeg(self,data):
        newnode = Node(data)
        newnode.next = self.head
        self.head = newnode

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end = ' ')
            temp = temp.next

l1 = LinkedList()
l1.insertatbeg(45)
l1.insertatbeg(21)
l1.insertatbeg(67)
l1.display()
    

    