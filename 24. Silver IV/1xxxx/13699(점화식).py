# 링크: https://acmicpc.net/problem/13699
import sys

input = sys.stdin.readline

# dp 문제에서 점화식을 그대로 보여준다? 이건 그냥 떠먹여주는 문제이군요.

N:int = int(input().rstrip())

dp:list = [0 for _ in range(N+1)]

# 초기식
dp[0] = 1

# 점화식
for i in range(1, N+1, 1):
    for j in range(0, i, 1):
        dp[i] += dp[j] * dp[i-1-j]

print(dp[N])