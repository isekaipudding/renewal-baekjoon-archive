# 링크: https://acmicpc.net/problem/14606
import sys
import math

input = sys.stdin.readline

N:int = int(input().rstrip())

dp:list = [0 for _ in range(N+1)]
# 초기식
dp[0], dp[1] = 0, 0

# 점화식
for i in range(2, N+1, 1):
    a, b = int(math.floor(i/2)), int(math.ceil(i/2))
    dp[i] = a * b + dp[a] + dp[b]

print(dp[N])