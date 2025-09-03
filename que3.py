# 4.Write a program to reverse the list.
fruits = ["apple", "banana", "cherry", "date"]

i = 0
j = len(fruits) - 1

while i < j:
    fruits[i], fruits[j] = fruits[j], fruits[i]
    i += 1
    j -= 1

print("After reversing:", fruits)
