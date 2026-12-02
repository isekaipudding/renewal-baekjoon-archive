# 링크: https://acmicpc.net/problem/11437
import sys
from collections import deque

input = sys.stdin.readline

def get_lca(u, v):
    while depth[u] != depth[v]:
        if depth[u] > depth[v]:
            u = parent[u]
        else:
            v = parent[v]
    
    while u != v:
        u = parent[u]
        v = parent[v]
        
    return u

def bfs():
    queue = deque([1])
    visited[1] = True
    
    while queue:
        current:int = queue.popleft()
        
        for node in graph[current]:
            if not visited[node]:
                visited[node] = True
                parent[node] = current
                depth[node] = depth[current] + 1
                queue.append(node)

N:int = int(input().rstrip())

graph:list = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent:list = [0 for _ in range(N + 1)]
depth:list = [0 for _ in range(N + 1)]
visited:list = [False for _ in range(N + 1)]

# 너비 우선 탐색 실행
bfs()

M:int = int(input().rstrip())
for _ in range(M):
    u, v = map(int, input().split())
    print(get_lca(u, v))