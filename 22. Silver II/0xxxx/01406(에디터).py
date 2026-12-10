# 링크: https://acmicpc.net/problem/1406
import sys

input = sys.stdin.readline

left:list = list(input().rstrip())
right:list = []

N:int = int(input().rstrip())

for _ in range(N):
    L:list = list(map(str, input().split()))
    command:list = L[0]
    if command == "L":
        if left:
            right.append(left.pop())
    if command == "D":
        if right:
            left.append(right.pop())
    if command == "B":
        if left:
            left.pop()
    if command == "P":
        left.append(L[1])
        
result:str = ''.join(map(str, left)) + ''.join(map(str, right[::-1]))
print(result)