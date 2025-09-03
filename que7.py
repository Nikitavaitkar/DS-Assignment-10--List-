# 7. Write a program to create a new list from existing list which contains cube of
#each number of list.
n = int(input("Enter the number of elements in the list: "))

originalList = []
for i in range(n):
    num = int(input(f"Enter element {i+1}: "))
    originalList.append(num)

cubeList = []
for item in originalList:
    cube = item * item * item  # Cube 
    cubeList.append(cube)

print("Original List:", originalList)
print("Cube List:", cubeList)