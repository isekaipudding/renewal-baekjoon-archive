# 링크: https://acmicpc.net/problem/1788
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

dp:list = [0 for _ in range(abs(N) + 1)]
dp[0] = 0

if N == 0: # 0인 경우
    print(0)
    print(dp[0])
elif N > 0: # 양수인 경우
    dp[1] = 1
    for i in range(2, N + 1, 1):
        dp[i] = (dp[i - 2] + dp[i - 1]) % 10**9
    print(1)
    print(dp[N])
else: # 음수인 경우
    dp[1] = 1
    for i in range(2, abs(N) + 1, 1):
        dp[i] = (dp[i - 2] + dp[i - 1]) % 10**9
    if abs(N) % 2 == 0:
        print(-1)
        print(dp[abs(N)])
    else:
        print(1)
        print(dp[abs(N)])