# 링크: https://acmicpc.net/problem/7449
import sys
from collections import deque

# 쓰레기 문제

read = sys.stdin.buffer.read

tokens:list[bytes] = read().split()
it = iter(tokens)

def bfs(start:int, end:int, graph:list[list[int]]) -> int:
    dist:list[int] = [-1] * len(graph)
    q = deque([start])
    dist[start] = 0

    while q:
        u: int = q.popleft()
        if u == end:
            break
        du: int = dist[u]
        for v in graph[u]:
            if dist[v] == -1:
                dist[v] = du + 1
                q.append(v)

    return dist[end]  # 최단 간선 수

N:int = int(next(it))
graph:list[list[int]] = [[] for _ in range(N)]

for _ in range(N):
    u:int = int(next(it))
    nc:int = int(next(it))
    for _ in range(nc):
        v:int = int(next(it))
        graph[u].append(v)
        graph[v].append(u) # 무방향 보장(중복이 있어도 BFS는 문제 없음)

c1:int = int(next(it))
c2:int = int(next(it))

edges:int = bfs(c1, c2, graph)
print(f"{c1} {c2} {edges - 1}")