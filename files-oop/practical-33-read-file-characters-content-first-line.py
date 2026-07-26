"""
Practical 33 : Read File Characters Content First Line
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
f=open("std.txt","r")
text=f.read()
print("1.only first 10 characters:")
print(text[:10])
print("2.all contect of file")
print(text)
print("3.only first line.")
lines=text.split("\n")
if len(lines) > 1:
    print(lines[0])
f.close()
