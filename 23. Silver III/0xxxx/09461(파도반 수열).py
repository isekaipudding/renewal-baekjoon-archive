# 링크: https://acmicpc.net/problem/9461
import sys

input = sys.stdin.readline

dp:list = [0 for _ in range(101)]

# 초기식
dp[0] = 0
dp[1] = 1
dp[2] = 1
dp[3] = 1
dp[4] = 2

# 점화식
for i in range(5, 101, 1):
    dp[i] = dp[i-1] + dp[i-5]

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    print(dp[N])