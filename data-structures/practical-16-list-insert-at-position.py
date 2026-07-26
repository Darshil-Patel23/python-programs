"""
Practical 16 : List Insert at Position
Course : Python Programming - B.Sc. CA&IT Sem III
Author : Darshilkumar Patel
"""
mylist = []
size = int(input("Enter the size of the list: "))
for i in range(size):
    element = int(input(f"Enter element {i + 1}: "))
    mylist.append(element)
print("List:", mylist)

position = int(input("Enter position to insert at: "))
new_element = int(input("Enter new element: "))
mylist.insert(position, new_element)
print("List after insert:", mylist)

# Expected Output:
# Enter the size of the list: 3
# Enter element 1: 10
# Enter element 2: 20
# Enter element 3: 30
# List: [10, 20, 30]
# Enter position to insert at: 1
# Enter new element: 15
# List after insert: [10, 15, 20, 30]
