# 링크: https://acmicpc.net/problem/16395
import sys

input = sys.stdin.readline

# 수학 조합론으로 더 간단하게 해결합니다.
dp:list = [1 for _ in range(31)]
# 초기식
dp[0] = 1
# 점화식
for i in range(1, 31):
    dp[i] = i * dp[i-1]

# 1-based -> 0-based
N, K = map(int, input().split())
N, K = N-1, K-1

# 바로 출력
print(dp[N] // dp[N-K] // dp[K])