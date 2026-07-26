"""
Practical 20 : List Pop Demo
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
mylist = [10, 20, 30, 40, 50]
print("List:", mylist)

popped = mylist.pop()
print("Popped element:", popped)
print("List after pop():", mylist)

popped_at = mylist.pop(1)
print("Popped element at index 1:", popped_at)
print("Final list:", mylist)
