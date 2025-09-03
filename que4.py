# 3. Write a program to find the second largest element in the list.
li = [100, 800, 30, 50, 20, 40, 70]

max = li[0]
smax = 0

for i in range(1, len(li)):
    if li[i] > max:
        smax = max
        max = li[i]
    elif li[i] > smax and li[i] != max:
        smax = li[i]

print("Second largest element is:", smax)
