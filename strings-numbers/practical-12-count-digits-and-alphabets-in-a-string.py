"""
Practical 12 : Count Digits and Alphabets in a String
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
str=input("enter a string:")
d=0
a=0

for c in str:
    if c.isdigit():
         d+=1
    elif c.isalpha():
         a+=1
    else:
       pass         

print("aplphabrt is",a)
print("number is",d)
