t = int(input())

for _ in range(t):
    h,m = map(int, input().split())
    minutes_left = (23 - h) * 60 + (60 - m)
    print(minutes_left)
    
