# 링크: https://acmicpc.net/problem/2667
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def check_graph_range(r, c):
    if 0 <= r < N and 0 <= c < N:
        return True
    return False

def bfs(root):
    queue = deque([root])
    count:int = 0
    while queue:
        r, c = queue.popleft()
        count += 1
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if visited[nr][nc] == False and graph[nr][nc] == "1":
                    visited[nr][nc] = True
                    queue.append((nr, nc))
    return count

N:int = int(input().rstrip())
graph:list = []

for _ in range(N):
    graph.append(list(input().rstrip()))

visited:list = [[False for _ in range(N)] for _ in range(N)]

components:int = 0
result:list = []
for r in range(N):
    for c in range(N):
        if visited[r][c] == False and graph[r][c] == "1":
            visited[r][c] = True
            components += 1
            result.append(bfs((r, c)))
            
result.sort()

print(components)
print("\n".join(map(str, result)))