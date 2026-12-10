# 링크: https://acmicpc.net/problem/21736
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def check_graph_range(r, c):
    if 0 <= r < row and 0 <= c < col:
        return True
    return False

def bfs():
    global result
    
    root:tuple = start
    queue = deque([root])
    while queue:
        node:tuple = queue.popleft()
        r, c = node[0], node[1]
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc) and visited[nr][nc] == False:
                visited[nr][nc] = True
                if graph[nr][nc] == "O" or graph[nr][nc] == "P":
                    queue.append((nr, nc))
                if graph[nr][nc] == "P":
                    result += 1

row, col = map(int, input().split())
visited:list = [[False for _ in range(col)] for _ in range(row)]
graph:list = []

for _ in range(row):
    graph.append(list(input().rstrip()))
    
start:tuple = (0, 0)

for r in range(row):
    for c in range(col):
        if graph[r][c] == "I":
            start = (r, c)
            visited[r][c] = True
            break
    
result:int = 0

bfs()

if result == 0:
    print("TT")
    sys.exit(0)

print(result)