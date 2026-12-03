# Why here is the code for array stabilization problem. 
# The goal is to find the minimum difference between the largest and second smallest or second largest and smallest elements in the array after sorting it.
n = int(input())
a = list(map(int, input().split())) # array of integers

a.sort() # sort the array in ascending order
print(a)

print(min(a[-1] - a[1], a[-2] - a[0])) # print the minimum difference between the largest and second smallest or second largest and smallest elements