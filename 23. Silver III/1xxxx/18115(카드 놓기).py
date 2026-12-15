# 링크: https://acmicpc.net/problem/18115
import sys
from collections import deque

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

L.reverse()

queue = deque()

for i in range(N):
    card:int = i + 1
    command:int = L[i]
    
    if command == 1:
        queue.appendleft(card)
    elif command == 2:
        TEMP:int = queue.popleft()
        queue.appendleft(card)
        queue.appendleft(TEMP)
    elif command == 3:
        queue.append(card)

print(" ".join(map(str, queue)))