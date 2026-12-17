a=[10,20,30,40]

while True:

    print("\n1.Addd")
    print("2.Remove")
    print("3.Delete")
    print("4.Update")
    print("5.Display")
    print("6.Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        n=int(input("Enter the element to add: "))
        a.append(n)
        print("Added element ",n)
    elif choice==2:
        a1=int(input("Enter the element to remove: "))
        if a1 in a:
            a.remove(a1)
            print("remove this element ",a1)
        else:
            print("Element not found in the list")
    elif choice==3:
        a2=int(input("enter the update position: "))
        if 1<=a2<=len(a):
            a.pop(a2-1)
            print("Deleted element at position",a2)
    elif choice==4:
        a3=int(input("Enter the update position: "))
        if 1<=a3<=len(a):
            new_value=int(input("Enter the new value: "))
            a[a3-1]=new_value
            print("updated the value: ",new_value)
    elif choice==5:
        print(a)
    
    elif choice==6:
        break
