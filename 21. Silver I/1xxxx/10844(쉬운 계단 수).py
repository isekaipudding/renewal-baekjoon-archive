# 링크: https://acmicpc.net/problem/10844
import sys

input = sys.stdin.readline

MOD = 1_000_000_000

N:int = int(input().rstrip())

dp:list = [[0 for _ in range(10)] for _ in range(N)]

# 초기식
for i in range(10):
    dp[0][i] = 1

# 점화식
for i in range(1, N, 1):
    dp[i][0] = dp[i-1][1]
    for j in range(1, 9, 1):
        dp[i][j] = (dp[i-1][j-1] + dp[i-1][j+1]) % MOD
    dp[i][9] = dp[i-1][8]

print((sum(dp[N-1]) - dp[N-1][0]) % MOD)