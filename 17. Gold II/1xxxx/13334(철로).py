# 링크 : https://acmicpc.net/problem/13334
import sys
import heapq

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = []
for _ in range(N):
    home, office = map(int, input().split())
    L.append((min(home, office), max(home, office)))
D:int = int(input().rstrip())

L.sort(key = lambda x: (x[1], x[0]))
TEMP:int = L[0][0]
heap:list = []

result:int = 0

for i in range(N):
    start, end = L[i]
    
    if end - start > D:
        continue
    heapq.heappush(heap, L[i])
    
    if end > TEMP + D:
        while heap and heap[0][0] + D < end:
            heapq.heappop(heap)
    TEMP = heap[0][0]
    
    result = max(result, len(heap))

print(result)