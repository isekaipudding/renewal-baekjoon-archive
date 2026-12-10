# 링크: https://acmicpc.net/problem/2410
import sys

input = sys.stdin.readline

MOD = 1_000_000_000

N:int = int(input().rstrip())

dp:list = [0 for _ in range(N+1)]

# 초기식
dp[0], dp[1] = 0, 1

# 점화식
for i in range(2, N+1, 1):
    dp[i] = dp[i-1] + dp[i//2] * ((i%2) ^ 1)

print(dp[N] % MOD)