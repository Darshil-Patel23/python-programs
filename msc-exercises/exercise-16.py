"""
Exercise 16
Course : Python Framework (Django & Flask) — M.Sc. IT Sem II
Author : Darshilkumar Patel
"""
x = int(input("Enter Value Of x:"))
y = int(input("Enter Value Of y:"))
z = int(input("Enter Value Of z:"))

# Using 'and'
if x < y and z < y:
    print("Both conditions are true.")

# Using 'or'
if x > y or z < y:
    print("At least one condition is true.")

# Using 'not'
if not (x == y):
    print("x is not equal to y.")
