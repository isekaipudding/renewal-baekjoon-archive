# 링크 : https://acmicpc.net/problem/1766
import sys
import heapq

input = sys.stdin.readline

N, M = map(int, input().split())

# 인접 리스트
graph:list = [[] for _ in range(N + 1)]
degree:list = [0 for _ in range(N + 1)]

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    degree[v] += 1

result:list = []
pq:list = []

# 진입 차수가 0인 것을 모두 힙에 삽입
for i in range(1, N + 1, 1):
    if degree[i] == 0:
        heapq.heappush(pq, i)

while pq:
    current:int = heapq.heappop(pq)
    result.append(current)
    
    for p in graph[current]:
        degree[p] -= 1
        if degree[p] == 0:
            heapq.heappush(pq, p)

print(*result)