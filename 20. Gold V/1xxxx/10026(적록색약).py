# 링크: https://acmicpc.net/problem/10026
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def check_graph_range(r, c):
    if 0 <= r < N and 0 <= c < N:
        return True
    return False

def bfs1(root, value):
    queue = deque([root])
    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if visited[nr][nc] == False and graph[nr][nc] == value:
                    visited[nr][nc] = True
                    queue.append((nr, nc))

def bfs2(root, value):
    queue = deque([root])
    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if visited[nr][nc] == False:
                    if value == "R" or value == "G":
                        if graph[nr][nc] == "R" or graph[nr][nc] == "G":
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                    if value == "B":
                        if graph[nr][nc] == "B":
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                            
N:int = int(input().rstrip())
graph:list = [list(input().rstrip()) for _ in range(N)]

visited:list = [[False for _ in range(N)] for _ in range(N)]
first_components:int = 0
for r in range(N):
    for c in range(N):
        if visited[r][c] == False:
            first_components += 1
            visited[r][c] = True
            bfs1((r, c), graph[r][c])

visited:list = [[False for _ in range(N)] for _ in range(N)]
second_components:int = 0
for r in range(N):
    for c in range(N):
        if visited[r][c] == False:
            second_components += 1
            visited[r][c] = True
            bfs2((r, c), graph[r][c])
            
print(first_components, second_components)