# 링크: https://acmicpc.net/problem/18422
import sys
from collections import deque

input = sys.stdin.readline

dr:list[int] = [-1, 1, 0, 0]
dc:list[int] = [0, 0, -1, 1]

def bfs(r:int, c:int) -> None:
    q:deque[tuple[int, int]] = deque([(r, c)])
    visited[r][c] = True

    while q:
        curr_r, curr_c = q.popleft()

        for i in range(4):
            nr:int = curr_r + dr[i]
            nc:int = curr_c + dc[i]

            if 0 <= nr < N and 0 <= nc < M:
                if grid[nr][nc] == '*' and not visited[nr][nc]:
                    visited[nr][nc] = True
                    q.append((nr, nc))

N, M = map(int, input().split())
grid:list[str] = [input().rstrip() for _ in range(N)]
visited:list[list[bool]] = [[False] * M for _ in range(N)]

rectangle_count:int = 0

for i in range(N):
    for j in range(M):
        if grid[i][j] == '*' and not visited[i][j]:
            bfs(i, j)
            rectangle_count += 1

print(rectangle_count)