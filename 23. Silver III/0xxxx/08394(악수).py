# 링크: https://acmicpc.net/problem/8394
import sys

input = sys.stdin.readline

MOD = 10

def pisano_period(N):
    previous, current = 0, 1
    
    for i in range(N * N):
        previous, current = current, (previous + current) % N
        if previous == 0 and current == 1:
            return i + 1

N:int = int(input().rstrip())

period:int = pisano_period(MOD)
dp:list = [0 for _ in range(period)]
dp[0], dp[1] = 1, 1
for i in range(2, period, 1):
    dp[i] = (dp[i-1] + dp[i-2]) % MOD
    
print(dp[N % period])