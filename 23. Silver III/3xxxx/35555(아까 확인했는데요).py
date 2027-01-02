# 링크: https://acmicpc.net/problem/35555
import sys

read = sys.stdin.read
write = sys.stdout.write

tokens:list = read().split()
data = iter(tokens)

N:int = int(next(data))
Q:int = int(next(data))

check1:list = [0] * (N + 1)
check2:list = [False] * (N + 1)

current:int = 0
best:int = 0

for _ in range(Q):
    cmd = int(next(data))
    index = int(next(data))

    if cmd == 0:
        if check1[index] == 3:
            current -= 1
        check1[index] = 0
        check2[index] = False
    if cmd == 1:
        check1[index] |= 1
    if cmd == 2:
        check1[index] |= 2
    
    if check1[index] == 3 and not check2[index]:
        current += 1
        check2[index] = True
    
    if current > best:
        best = current

print(best)