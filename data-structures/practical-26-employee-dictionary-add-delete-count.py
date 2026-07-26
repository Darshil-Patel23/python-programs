"""
Practical 26 : Employee Dictionary Add Delete Count
Course : Python Programming — B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
employee={"empno":12,"name":"darshil","deptno":2,"basic salary":25000,"da":4500,"hra":5000,"ta":1200}

print("1.add item professional tax.")
print("2.delete item ta.")
print("3.print total items in dictionary.")
print("4.print all values from dictionory")

c=int(input("enter your choice:"))

if(c==1):
    employee["professional tax"]=5555
    print(employee)
elif(c==2):
   del employee['ta']
   print(employee)
elif(c==3):
   (len(employee))
elif(c==4):
    print(employee['empno'])
    print(employee['name'])
    print(employee['deptno'])
    print(employee['basic salary'])
    print(employee['da'])
    print(employee['hra'])
    print(employee['ta'])
else:
    print("invalid choice.")
