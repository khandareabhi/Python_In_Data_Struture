stack = []

stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)
stack.append(50)
stack.append(60) # add the new value is 60

print(stack)

stack.pop()
stack.pop()
stack.pop()
stack.pop()# delete the element using  the pop

print(stack)

print(stack[::-1]) # get the last element in this for the easy way in this for the improvement in this 

if len(stack)==0:
    print("Empty stack") #stack is empty see there
else:
    print("Not Empty") # stack is not empty

print(stack[::-1])
