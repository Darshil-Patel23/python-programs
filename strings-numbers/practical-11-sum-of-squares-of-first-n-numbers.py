"""
Practical 11 : Sum of Squares of First N Numbers
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
n=eval(input("enter number:"))
sum=0
for i in range(1,n+1):
    sum=sum+(i*i)
    print(sum)
