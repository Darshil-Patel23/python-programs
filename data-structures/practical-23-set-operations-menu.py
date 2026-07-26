"""
Practical 23 : Set Operations Menu
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
s={11,22,33,44,55}

while True:
    print("1.print all elements of set.")
    print("2.add element set")
    print("3.remove elemete from set.")
    print("4.clear the set.")
    print("5.delete set.")
    print("6.exit")
    
    ch=int(input("enter your choice:"))
    
    if(ch==1):
        print(s)
    elif(ch==2):
        a=int(input("enter element you want to add:"))
        s.add(a)
        print(s)
    elif(ch==3):
        r=int(input("enter element you want to remove:"))
        s.remove(r)
        print(s)
    elif(ch==4):
        s.clear()
        print(s)
    elif(ch==5):
        del(s)
        print(s)
    else:
        break
