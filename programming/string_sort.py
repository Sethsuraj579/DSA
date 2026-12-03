# Why here is the code for string sorting problem.
# The goal is to check if the characters in the string are consecutive in ASCII order.
for _ in range(int(input())):
    s = input()

    if len(set(s)) != len(s): # duplicate characters
        print("No")
        continue

    s = sorted(s)
    print("Yes" if all(ord(s[i]) - ord(s[i - 1]) == 1 # ASCII code difference
                        for i in range(1, len(s))) else "No") # consecutive characters