# 링크: https://acmicpc.net/problem/2178
import sys
from collections import deque

input = sys.stdin.readline

# BFS(너비 탐색 알고리즘) 방식을 채택합니다.
def bfs(matrix, n, m):
    dx = [0, 0, 1, -1]
    dy = [1, -1, 0, 0]
    
    queue = deque([(0, 0, 1)])  # (x, y, distance)
    visited = [[False]*m for _ in range(n)]
    visited[0][0] = True
    
    while queue:
        x, y, distance = queue.popleft()
        
        # 도착점에 도달했는지 확인
        if x == n - 1 and y == m - 1:
            return distance
        
        # 인접한 칸 탐색
        for i in range(4):
            new_x = x + dx[i]
            new_y = y + dy[i]
            
            # 유효한 위치인지 확인
            if 0 <= new_x < n and 0 <= new_y < m and not visited[new_x][new_y] and matrix[new_x][new_y] == 1:
                visited[new_x][new_y] = True
                queue.append((new_x, new_y, distance + 1))
    
    return -1  # 도착할 수 없는 경우

n, m = map(int, input().split())
matrix = []

for _ in range(n):
    line = list(map(int, input().strip()))
    matrix.append(line)

least_cells = bfs(matrix, n, m)
print(least_cells)