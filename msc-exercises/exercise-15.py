"""
Exercise 15
Course : Python Framework (Django & Flask) — M.Sc. IT Sem II
Author : Darshilkumar Patel
"""
#Comparison Operator

a=input("Enter Value Of a:")
b=input("Enter Value Of b:")


print("---Equal---")
if a==b:
    print(a,"Is Equal To ",b)
else:
    print(a,"Is Not Equal To",b)

print("---Not Equal---")
if a!=b:
    print(a,"Is Not Equal To",b)  
else:
    print(a,"Is Equal To ",b)

print("---Greater Than---")
if a>b:
    print(a,"Greater Than ",b)
else:
    print(b,"Is Greater Than",a)

print("---Less Than---")
if a<b:
    print(a,"Is Less Than ",b)
else:
    print(b,"Is Less Than",a)

print("---Greater Than Of Equal---")
if a>=b:
    print(a,"Is Greater Than Or Equal To",b)
else:
    print(b,"Is Greater Than Or Equal To",a)

print("---Less Than Of Equal---")
if a<=b:
    print(a,"Is Less Than Or Equal To",b)
else:
    print(b,"Is Less Than Or Equal To",a)
