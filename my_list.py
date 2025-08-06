# step 1: Create an empty list
my_list = []

# step 2: Add elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print(my_list)

# step 3:insert an element at a specific position
my_list.insert(1, 15)
print(my_list)

# step 4: Extend the list with [50, 60, 70]
my_list.extend([50, 60, 70])
print(my_list)

# step 5: Remove the last element
my_list.pop()
print(my_list)

# step 6: Sort the list in ascending order
my_list.sort()
print(my_list)

# step 7: Find and print the index of element 30
print(my_list.index(30))