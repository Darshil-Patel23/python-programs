"""
Practical 17 : List Extend and Length
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
mylist = [10, 20, 30, 40, 50]
print("List:", mylist)

more = [60, 70]
mylist.extend(more)
print("List after extend:", mylist)
print("Length of the list:", len(mylist))
