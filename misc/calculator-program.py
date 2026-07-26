"""
Calculator Program
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
#calculator

def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    if(y==0):
        print("division with 0 is not posiible")
    else:
        return x/y
