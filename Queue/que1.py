class queue:
    def __init__(self):
        self.values=[]

    def enqueue(self,value):
        self.values.append(value)

    def dequeue(self):
        if len(self.values)==0:
            return None
        else:
            return self.values.pop(0) #help to delete the element 



q1=queue() # create the class object of queue USE THE CLASS TO ACCESS 

q1.enqueue(10)  # using add the 10
q1.enqueue(20)  # using added the all element in the queue

q1.enqueue(30) 

q1.enqueue(40) #updated this 

q1.enqueue(50) # updated this  add the 50 in the 
q1.enqueue(60)

q1.enqueue(70)

print(q1.dequeue()) #deleted the item in that 

print(q1.values) # prints all values in that 

