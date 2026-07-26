"""
Practical 19 : Remove Multiple Elements Using Iterator
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
mylist = []
size = int(input("Enter the size of the list: "))
for i in range(size):
    element = int(input(f"Enter element {i + 1}: "))
    mylist.append(element)
print("List:", mylist)

to_remove = input("Enter elements to remove (space separated): ").split()
to_remove = [int(x) for x in to_remove]

# remove more than one element using an iterator-based approach
mylist = [x for x in mylist if x not in to_remove]
print("List after removing:", mylist)
