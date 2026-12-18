# 링크: https://acmicpc.net/problem/13301
import sys

input = sys.stdin.readline

# dp1: 피보나치 수열
# dp2: 직사각형 둘레

LIMIT = 80

dp1:list = [0 for _ in range(LIMIT + 1)]
# dp1 초기식
dp1[0], dp1[1] = 0, 1

# dp1 점화식
for i in range(2, LIMIT + 1, 1):
    dp1[i] = dp1[i-1] + dp1[i-2]
    
dp2:list = [0 for _ in range(LIMIT + 1)]
# dp2 초기식
dp2[1] = 4

# dp2 점화식
for i in range(2, LIMIT + 1, 1):
    dp2[i] = dp2[i-1] + 2 * dp1[i]
    
N:int = int(input().rstrip())
print(dp2[N])