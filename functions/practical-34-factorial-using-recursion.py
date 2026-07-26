"""
Practical 34 : Factorial Using Recursion
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
def fact(n):
    if n > 1:
        return n*fact(n-1)
    else:
        return(1)


n=int(input("enter the number:"))
f=fact(n)
print("factorial of",n,"is",f)    

fact(n)
