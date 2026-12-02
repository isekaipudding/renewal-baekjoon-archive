# 링크: https://acmicpc.net/problem/1520
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1_000_000)

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def dfs(x, y):
    if x == M - 1 and y == N - 1:
        return 1

    if dp[x][y] != -1:
        return dp[x][y]

    total:int = 0
    current:int = h[x][y]

    for dx, dy in directions:
        nx:int = x + dx
        ny:int = y + dy
        if 0 <= nx < M and 0 <= ny < N:
            if h[nx][ny] < current:
                total += dfs(nx, ny)

    dp[x][y] = total
    return total

M, N = map(int, input().split())

h:list = []
for _ in range(M):
    h.append(list(map(int, input().split())))

dp:list = [[-1 for _ in range(N)] for _ in range(M)]


print(dfs(0, 0))