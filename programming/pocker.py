t = int(input()) # number of test cases

for _ in range(t):
    n, m, k = map(int, input().split()) # number of elements, number of operations, and the maximum number of operations allowed per element

    mx = n // k # maximum number of operations that can be performed on each element    

    if m <= mx: # if the number of operations is less than or equal to the maximum number of operations allowed per element, then print m
        print(m)
    else:
        rem = m - mx
        print(mx - (rem + k - 2) // (k - 1)) # print the number of operations that can be performed on each element after the maximum number of operations has been reached
