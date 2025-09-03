# 2. Write a program to find maximum and minimum element in a list.
li = [10,30,50,20,40,70]
max = li[0]
for  i in range(1, len(li)):
    if(li[i] > max):
        max = li[i]

print("maximum no is",max)        

li = [10, 30, 50, 20, 40, 70]
min = li[0]
for i in range(1, len(li)):
    if li[i] < min:
        min = li[i]

print("minimum no is", min)
