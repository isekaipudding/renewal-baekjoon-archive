# 링크: https://acmicpc.net/problem/2161
import sys
from collections import deque

# 2164번(카드2) 문제 복습하기 전에 먼저 이 문제를 풀어야 큐 자료구조를 이해할 수 있을 것으로 보입니다.
# 큐 자료구조 기초 문제입니다.

input=sys.stdin.readline

N:int = int(input().rstrip())

queue = deque([i for i in range(1, N+1, 1)])

result = []

while queue:
    result.append(queue.popleft())
    queue.rotate(-1) # rotate()로 리스트를 회전합니다. rotate(-1)일 때 queue=[1,2,3]이면 [2,3,1]이 됩니다.
    
print(" ".join(map(str, result)))