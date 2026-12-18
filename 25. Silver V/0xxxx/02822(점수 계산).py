# 링크: https://acmicpc.net/problem/2822
import sys

input = sys.stdin.readline

L:list = []
for i in range(1, 9, 1):
    N:int = int(input().rstrip())
    L.append((N, i))
    
L.sort(key=lambda x: x[0])

total:int = 0
numbers:list = []
for i in range(3, 8, 1):
    total += L[i][0]
    numbers.append(L[i][1])
    
numbers.sort()

print(total)
print(*numbers)