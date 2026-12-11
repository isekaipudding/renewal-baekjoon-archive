# 링크: https://acmicpc.net/problem/1003
import sys

input = sys.stdin.readline

dp:list = [0 for _ in range(41)]

# 초기식
dp[1] = 1

# 점화식
for i in range(2, 41, 1):
    dp[i] = dp[i-1] + dp[i-2]

T:int = int(input().rstrip())
N:int = 0

for i in range(T):
    N = int(input().rstrip())
    if N == 0:
        print("{} {}".format(1, dp[0]))
    elif 1 <= N and N <= 40:
        print("{} {}".format(dp[N-1], dp[N]))