# 링크: https://acmicpc.net/problem/2553
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

# 초기식(dp[0] = 1, dp[1] = 1)
dp:list = [1 for _ in range(N+1)]

for i in range(2, N+1, 1):
    # 점화식
    dp[i] = dp[i-1] * i
    while dp[i] % 10 == 0:
        dp[i] = dp[i] // 10
    dp[i] = dp[i] % 1000000 # 1000000으로 수정합니다.
    
if 0 < N and N < 20001: # 범위 지정을 잘못했습니다.
    print(dp[N] % 10) # 10 나눈 나머지를 출력합니다.