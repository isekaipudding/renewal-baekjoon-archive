# 링크: https://acmicpc.net/problem/4963
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]

while True:
    col, row = map(int, input().split())
    if row == 0 and col == 0:
        break
    graph:list = []
    for _ in range(row):
        graph.append(list(map(int, input().split())))
    visited:list = [[False for _ in range(col)] for _ in range(row)]
    
    result:int = 0
    for i in range(row):
        for j in range(col):
            if not visited[i][j] and graph[i][j] == 1:
                result += 1
                
                # bfs로 탐색을 시작합니다.
                queue = deque([(i, j)])
                visited[i][j] = True
                while queue:
                    r, c = queue.popleft()
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        # 범위 체크
                        if 0 <= nr < row and 0 <= nc < col:
                            if not visited[nr][nc] and graph[nr][nc] == 1:
                                queue.append((nr, nc))
                                visited[nr][nc] = True

    print(result)