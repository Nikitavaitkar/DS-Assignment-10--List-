# 9. Write a program of having n number of elements in the list and find out even
#and odd elements in that list and then create two separate lists which will have
#even elements and other will have odd elements.

n = int(input("Enter the number of elements in the list: "))
original_list = []
for i in range(n):
    num = int(input(f"Enter element {i+1}: "))
    original_list.append(num)

even_list = []
odd_list = []

for item in original_list:
    if item % 2 == 0:
        even_list.append(item)
    else:
        odd_list.append(item)

print("Original List:", original_list)
print("Even Elements List:", even_list)
print("Odd Elements List:", odd_list)
