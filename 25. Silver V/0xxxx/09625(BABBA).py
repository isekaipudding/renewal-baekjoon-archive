# 링크: https://acmicpc.net/problem/9625
import sys

input = sys.stdin.readline

dp:list = [None for _ in range(46)]

# 초기식
dp[0] = (1, 0)
dp[1] = (0, 1)

# 점화식
for i in range(2, 46, 1):
    a, b = dp[i-1][0] + dp[i-2][0], dp[i-1][1] + dp[i-2][1]
    dp[i] = (a, b)

K:int = int(input().rstrip())

print(*dp[K])