"""
Practical 03 : Minimum of Two Numbers
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
n1=int(input("Enter Number 1:"))
n2=int(input("Enter Number 2:"))

if(n1 < n2):
    print(n1,"is minimum")
elif(n2 < n1):
    print(n2,"is minimum")
else:
    print("both are equal")
