"""
Practical 22 : Tuple Operations Menu
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
t=(33,44,55,66,77)
while True:
    print("1.Print all elements of tuple.")
    print("2.print specific element of tuple.")
    print("3.print total elements of tuple.")
    print("4.check specific item in tuple.")
    print("5.delete tuple.")
    print("6.exit")
    
    ch=int(input("enter your choice:"))
    
    if(ch==1):
        print(t)
    elif(ch==2):
        i=int(input("enter the index value:"))
        print("specific element of tuple is:",t[i])
    elif(ch==3):
        print(len(t))
    elif(ch==4):
        Flag=False
        e=int(input("enter specific item you want to check:"))
        for i in range(0,len(t)):
            if([i]==e):
                flag=True
                break
            if Flag==True:
                print("element is present")
            else:
                print("element id not present")
    elif(ch==5):
           del(t)
    else:
        break
