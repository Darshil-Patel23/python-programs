"""
Exercise 11
Course : Python Framework (Django & Flask) — M.Sc. IT Sem II
Author : Darshilkumar Patel
"""
#Tuple

t1=(0,-1,23,12,2001,100)
print(type(t1))

t2=("RED","GREEN","BLUE","YELLOW")
print(t2)
print(t2[2])

#tuple slicing
print(t2[0:3])

#Using + and * operators in Tuple
tup1=(1,2,3)
tup2=(4,5,6)
tup3=(7,8,9)

tup_123=tup1+tup2+tup3
print(tup_123)

print(tup1*8)
