# 링크: https://acmicpc.net/problem/14938
import sys

input = sys.stdin.readline

INF = 10 ** 6

N, M, R = map(int, input().split())
L:list = [0] + list(map(int, input().split()))

dp:list = [[0 for _ in range(N+1)] for _ in range(N+1)]

# 초기식
for i in range(1, N+1, 1):
    for j in range(1, N+1, 1):
        if i != j:
            dp[i][j] = INF
for _ in range(R):
    u, v, w = map(int, input().split())
    dp[u][v] = w
    dp[v][u] = w
    
for k in range(1, N+1, 1):
    for i in range(1, N+1, 1):
        for j in range(1, N+1, 1):
            dp[i][j] = min(dp[i][j], dp[i][k] + dp[k][j])
            
result:int = 0
for i in range(1, N+1, 1):
    TEMP:int = 0
    for j in range(1, N+1, 1):
        if dp[i][j] <= M:
            # 아 맞다 i가 아니라 j였지
            TEMP += L[j]
    result = max(result, TEMP)

print(result)