# 링크: https://acmicpc.net/problem/2342
import sys

input = sys.stdin.readline

INF = 10**9

def cost(x, y):
    if x == y:
        return 1
    if x == 0:
        return 2
    if abs(x - y) == 2:
        return 4
    return 3

L:list = list(map(int, input().split()))
steps:list = L[:-1] # 마지막 0 제거
n:int = len(steps)

dp = [[[INF for _ in range(5)] for _ in range(5)] for _ in range(n + 1)]
dp[0][0][0] = 0

for i in range(n):
    d = steps[i]
    for l in range(5):
        for r in range(5):
            if dp[i][l][r] == INF:
                continue

            # 왼발을 d로
            if d != r:
                TEMP = dp[i][l][r] + cost(l, d)
                if TEMP < dp[i+1][d][r]:
                    dp[i+1][d][r] = TEMP

            # 오른발을 d로
            if d != l:
                TEMP = dp[i][l][r] + cost(r, d)
                if TEMP < dp[i+1][l][d]:
                    dp[i+1][l][d] = TEMP

result = INF
for l in range(5):
    for r in range(5):
        if dp[n][l][r] < result:
            result = dp[n][l][r]

print(result)