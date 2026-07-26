"""
Practical 13 : Total Percentage and Grade of a Student
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
n1=eval(input("enter marks 1:"))
n2=eval(input("enter marks 2:"))
n3=eval(input("enter marks 3:"))

cac=n1+n2+n3
print("total is:",cac)

per=cac/3
print("percentage is:",per)

if(per>= 80):
    print("grade:a")
elif(per>=70) and (per<80):
    print("grade:b")
elif(per>=60) and (per<70):
    print("grade:c")
elif(per>=40) and (per<60):
    print("grade:d")
else:
    print("fail")
