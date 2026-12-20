class Node:
    def __init__(self,data):
        self.data=data
        self.next=None



class Linked_list:
    def __init__(self):
        self.head=None
    
    def insert_begin(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    
    def insert_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node

    def delete_front(self):
        if self.head is None:
            print("list is empty")
        else:
            self.head=self.head.next
    
    def delete_end(self):
        if self.head is None:
            print("list is empty")
        elif self.head.next is None:
            self.head=None
        
        else:
            temp=self.head

            while temp.next.next:
                temp=temp.next
            temp.next=None
    
    def display(self):

        temp=self.head

        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")


l=Linked_list()
l.insert_begin(10)
l.insert_begin(20)

l.display()

l.insert_end(50)
l.insert_end(30)

l.display()
l.delete_front()

l.display()
l.delete_end()

l.display()



