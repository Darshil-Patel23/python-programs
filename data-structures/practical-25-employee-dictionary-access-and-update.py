"""
Practical 25 : Employee Dictionary Access and Update
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
employee={"employee no":1,"name":"darshil","deptno":45,"basic salary":25000,"da":100,"hra":1200,"ta":350}

print("1.access item of dictionary for keyname deptno.")
print("2.change the basic salary to 8000.")
print("3.print all values from dictorany.")

a=int(input("enter your choice:"))

if(a==1):
    print(employee['deptno'])
elif(a==2):
    print("before salary:",employee['basic salary'])
    employee['basic salary']=8000
    print("after salary:",employee['basic salary'])
elif(a==3):
    print(employee['employee no'])
    print(employee['name'])
    print(employee['deptno'])
    print(employee['basic salary'])
    print(employee['da'])
    print(employee['hra'])
    print(employee['ta'])
else:
    print("invalidd number")
