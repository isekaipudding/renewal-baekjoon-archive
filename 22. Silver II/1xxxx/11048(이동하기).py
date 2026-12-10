# 링크: https://acmicpc.net/problem/11048
import sys

input = sys.stdin.readline

R, C = map(int, input().split())

graph:list = [[0 for _ in range(C+1)]]
for _ in range(R):
    graph.append([0] + list(map(int, input().split())))

# dp 정의
# 초기식(dp[0][0], dp[0][1], dp[0][2], ... dp[0][c], dp[1][0], dp[2][0], ..., dp[r][0] 모두 0)
dp:list = [[0 for _ in range(C+1)] for _ in range(R+1)]

# 점화식
for r in range(1, R+1, 1):
    for c in range(1, C+1, 1):
        dp[r][c] = max(dp[r-1][c], dp[r][c-1], dp[r-1][c-1]) + graph[r][c]

print(dp[R][C])