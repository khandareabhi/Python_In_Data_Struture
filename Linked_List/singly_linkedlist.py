class Node:
    def __init__(self,data):
        self.data=data
        self.next=None


class LinkedList:

    def __init__(self):
        self.head=None

    def insert(self,data):
        new_node=Node(data)

        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
    
    def delete(self,data):
        temp=self.head

        if temp is None:
            print("linked list is empty")
            return

        if temp.data==data:
            self.head=temp.next
            return
        
        while temp.next:
            if temp.next.data==data:
                temp.next=temp.next.next
                return
            temp=temp.next
        print("deleted")
    
    def display(self):
        temp=self.head

        while temp:
            print(temp.data,end="->")
            temp=temp.next
        
        print("None")


l=LinkedList()
l.insert(10)
l.insert(20)
l.display()
l.delete(20)
l.display()
