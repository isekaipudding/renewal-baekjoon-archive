# 링크: https://acmicpc.net/problem/9711
import sys

input = sys.stdin.readline

LIMIT = 10000

dp:list = [0 for _ in range(LIMIT+1)]

# 초기식
dp[0], dp[1] = 0, 1

# 점화식
for i in range(2, LIMIT+1, 1):
    dp[i] = dp[i-1] + dp[i-2]

T:int = int(input().rstrip())

for i in range(1, T+1, 1):
    P, Q = map(int, input().split())
    result:int = dp[P] % Q
    print(f"Case #{i}: {result}")