# 링크: https://acmicpc.net/problem/14430
import sys

input = sys.stdin.readline

R, C = map(int, input().split())

graph:list = [list(map(int, input().split())) for _ in range(R)]

dp:list = [[0 for _ in range(C)] for _ in range(R)]

# 초기식
dp[0][0] = graph[0][0]

# 점화식 1
for r in range(1, R):
    dp[r][0] = dp[r-1][0] + graph[r][0]

# 점화식 2
for c in range(1, C):
    dp[0][c] = dp[0][c-1] + graph[0][c]

# 점화식 3
for r in range(1, R):
    for c in range(1, C):
        dp[r][c] = max(dp[r-1][c] + graph[r][c], dp[r][c-1] + graph[r][c])

print(dp[R-1][C-1])