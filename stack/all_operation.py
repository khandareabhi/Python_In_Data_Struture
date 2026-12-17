
stack=[]

while True:
    print("\n1.Push")
    print("2.Pop")
    print("3.Display")
    print("4.Exit")

    choice=int(input("Enter your choice: "))
    
    if choice==1:
        element=int(input("Enter the element to push: "))
        stack.append(element)
        print("pushed element",element)
    elif choice==2:
        if not stack:
            print("Stack is empty")
        else:
            pop_element=stack.pop()
            print("Popped element",pop_element)
    elif choice==3:
        if not stack:
            print("Stack is empty")
        else:
            print(stack)
    elif choice==4:
        break
    

    
