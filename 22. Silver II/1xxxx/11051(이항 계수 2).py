# 링크: https://acmicpc.net/problem/11051
import sys

input = sys.stdin.readline

def binomial_coefficient(N, K, MOD):
    # DP 테이블 초기화
    dp = [[0] * (N + 1) for _ in range(N + 1)]
    
    # 기본 경우
    for n in range(N + 1):
        dp[n][0] = 1  # C(n, 0) = 1
    for n in range(1, N + 1):
        dp[n][n] = 1  # C(n, n) = 1

    # 점화식을 통한 DP 테이블 채우기
    # 다이나믹 알고리즘 사용
    for n in range(1, N + 1):
        for k in range(1, min(n, K) + 1):
            dp[n][k] = (dp[n - 1][k - 1] + dp[n - 1][k]) % MOD
    
    return dp[N][K]

N, K = map(int, input().split())
MOD = 10007
print(binomial_coefficient(N, K, MOD))