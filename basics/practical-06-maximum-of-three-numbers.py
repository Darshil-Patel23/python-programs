"""
Practical 06 : Maximum of Three Numbers
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
n1=eval(input("Enter Number 1:"))
n2=eval(input("Enter Number 2:"))
n3=eval(input("Enter Number 3:"))

if(n1 > n2) and (n1 > n3):
    print(n1,"is maximum")
elif(n2 > n1) and (n2 > n3):
    print(n2,"is maximum")
elif(n3 > n1) and (n3 >n2):
    print(n3,"is maximum")
else:
   print("All Numbers Are Equial")
