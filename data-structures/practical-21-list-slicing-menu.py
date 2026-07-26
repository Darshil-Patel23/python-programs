"""
Practical 21 : List Slicing Menu
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
l=[11,22,33,44,55]
while True:
    print("1.print element in a range")
    print("2.print elements from begining to end.")
    print("3.print elements from specific position to end.")
    print("4.print all elements from begining to end.")
    print("5.print all elements in reverse.")
    print("6.exit")
    
    ch=int(input("enter your choice:"))
    
    if(ch==1):
        s=int(input("enter stating range:"))
        e=int(input("enter ending range:"))
        print(l[s:e+1])
    elif(ch==2):
        p=int(input("enter elemernts begining to end:"))
        print(l[0:p+1])
    elif(ch==3):
        i=int(input("enter specific position:"))
        print(l[i:])
    elif(ch==4):
        print("all value in list:",l[:])
    elif(ch==5):
        print("all values in reverse:",l[::-1])
    else:
         break
