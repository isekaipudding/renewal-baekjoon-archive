# 링크: https://acmicpc.net/problem/25418
import sys

input = sys.stdin.readline

LIMIT = 1_000_000

# 초기식의 index가 반드시 0일 필요는 없습니다.

dp:list = [0 for _ in range(LIMIT + 1)]

A, K = map(int, input().split())

# 초기식
dp[A] = 0

# 점화식
for i in range(A+1, K+1, 1) :
    if i % 2 == 0 and 2 * A <= i :
        dp[i] = min(dp[i-1], dp[i // 2]) + 1
    else :
        dp[i] = dp[i-1] + 1
        
print(dp[K])