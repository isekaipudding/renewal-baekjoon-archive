# 링크: https://acmicpc.net/problem/1463
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

dp:list = [0] * (N + 1)

# 초기식
dp[0] = -1

# 점화식
for i in range(2, N+1, 1):
    L:list = [dp[i-1] + 1]
    if i % 2 == 0:
        L.append(dp[i//2] + 1)
    if i % 3 == 0:
        L.append(dp[i//3] + 1)
    dp[i] = min(L)

print(dp[N])