# 링크: https://acmicpc.net/problem/6186
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs():
    clumps:int = 0
    for r in range(R):
        for c in range(C):
            if graph[r][c] == "#" and not visited[r][c]:
                clumps += 1
                queue = deque([(r, c)])
                visited[r][c] = True
                
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in directions:
                        nx: int = x + dx
                        ny: int = y + dy
                        if 0 <= nx < R and 0 <= ny < C:
                            if graph[nx][ny] == '#' and not visited[nx][ny]:
                                visited[nx][ny] = True
                                queue.append((nx, ny))
                                
    return clumps

R, C = map(int, input().split())

graph:list = []
for _ in range(R):
    graph.append(input().rstrip())
    
visited:list = [[False for _ in range(C)] for _ in range(R)]

result:int = bfs()
print(result)