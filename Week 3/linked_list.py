# 2. Linked List

# Node class
class Node:
    def __init__(self, data):
        self.data = data 
        self.next = None

# Linked list class
class LinkedList:
    def __init__(self):
        self.head = None

    def isempty(self):
        return self.head==None

    def append(self, data):
        if self.isempty():
            self.head = Node(data)
        else:
            temp = self.head
            while temp.next != None: # traverse upto None before
                temp = temp.next
            temp.next = Node(data)

    def delete(self, v):
        
        if self.isempty(): # if the list is empty
            return "Can't delete an element from an empty list"
        
        if self.head.data == v: # v found in the head itself
            self.head = self.head.next
            return 

        temp = self.head
        temp_pre = self.head
        while (temp.next!= None) and (temp.data!=v):
            temp_pre = temp
            temp = temp.next

        if temp.data == v: # v found somewhere in the list
            temp_pre.next = temp.next
            return 

        if temp.next == None: # v is not found in the list
            return "Element not found"
        
    def display(self):
        temp = self.head
        while temp.next != None:
            print(temp.data, end=", ")
            temp = temp.next
        print(temp.data, end="\n")

L = [1, 2, 5, 9, 4]
LL = LinkedList()

for i in L:
    LL.append(i)

LL.display() # 1, 2, 5, 9, 4
LL.delete(5)
LL.display() # 1, 2, 9, 4
