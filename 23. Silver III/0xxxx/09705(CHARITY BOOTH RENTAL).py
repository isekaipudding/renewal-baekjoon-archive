# 링크: https://acmicpc.net/problem/9705
import sys

input = sys.stdin.readline

LIMIT = 1000000

dp:list = [0 for _ in range(LIMIT+1)]

# 초기식
for i in range(0, 6, 1):
    dp[i] = 0
# 점화식
for i in range(6, LIMIT+1, 1):
    dp[i] = (i-4) // 2 + dp[i-3]

index:int = 0
while True:
    index += 1
    N:int = int(input().rstrip())
    if N == 0:
        break
    print(f"Case #{index}: {N}:{dp[N]}")