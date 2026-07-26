"""
Practical 30 : Gross Salary Function
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
empno=int(input("enter employee no:"))
ename=input("enter employee name:")
bsal=int(input("enter basic salarry:"))
hra=(bsal*10//100)
print("hra:",hra)
da=(bsal*90//100)
print("da:",da)
ptax=200
print("proftx:",ptax)
print("--------------------------")

def gsal(bsal,hra,da):
    sal=bsal+hra+da-ptax
    print("total salary:",(sal))
    return()
gsal(bsal,hra,da)
