# 링크: https://acmicpc.net/problem/2193
import sys

input = sys.stdin.readline

LIMIT = 90

dp:list = [0 for _ in range(LIMIT+1)]

# 초기식
dp[0], dp[1] = 0, 1

# 점화식
for i in range(2, LIMIT+1, 1):
    dp[i] = dp[i-1] + dp[i-2]

N:int = int(input().rstrip())
print(dp[N])