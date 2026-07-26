"""
Practical 32 : Append City State Address to File
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
f=open("std.txt","a")

city=input("enter city:")
state=input("enter state:")
address=input("enter address:")

f.write(f"city:{city}\n")
f.write(f"state:{state}\n")
f.write(f"address:{address}\n")
f.close()
