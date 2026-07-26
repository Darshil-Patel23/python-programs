"""
Practical 31 : Create a File with Student Details
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
f=open("std.txt","w")
roll_no=int(input("enter roll no:"))
name=input("enter name:")
class_name=input("enter class:")
hobbies=input("enter hobbies:")

f.write(f"roll no:{roll_no}\n")
f.write(f"name:{name}\n")
f.write(f"class:{class_name}\n")
f.write(f"hobbies:{hobbies}\n")
f.close()
