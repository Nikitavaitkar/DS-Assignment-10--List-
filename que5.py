# 5. Write a program to remove duplicates from the list.
n = int(input("Enter number of elements: "))

original_list = []
for i in range(n):
    num = int(input(f"Enter element {i+1}: "))
    original_list.append(num)

unique_list = []
for item in original_list:
    if item not in unique_list:
        unique_list.append(item)

print("Original List:", original_list)
print("List after removing duplicates:", unique_list)

