# 링크: https://acmicpc.net/problem/25214
import sys

input = sys.stdin.readline

# dp + greedy 합친 문제입니다.

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

# 다이나믹 프로그래밍 사용
dp:list = [0 for _ in range(N)]

# 초기식
dp[0] = 0
MIN = L[0] # 그리디 적용하기 위한 변수

# 점화식
for i in range(1, N, 1) :
    dp[i] = max(dp[i-1], L[i] - MIN)
    # 그리디 알고리즘 사용
    MIN = min(MIN, L[i])

print(*dp)