# 링크: https://acmicpc.net/problem/9507
import sys

input = sys.stdin.readline

dp:list = [0 for _ in range(68)]

# 초기값
dp[0], dp[1], dp[2], dp[3] = 1, 1, 2, 4

# 점화식
for i in range(4, 68, 1):
    dp[i] = dp[i-1] + dp[i-2] + dp[i-3] + dp[i-4]

T:int = int(input().rstrip())
for _ in range(T):
    N:int = int(input().rstrip())
    print(dp[N])