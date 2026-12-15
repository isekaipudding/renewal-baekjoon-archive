# 링크: https://acmicpc.net/problem/2491
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

# 예외 처리
if N == 1:
    print(1)
    sys.exit(0)

dp1:list = [1 for _ in range(N)]
dp2:list = [1 for _ in range(N)]

# 초기식
dp1[1], dp2[-1] = 1, 1

# 점화식
for i in range(1, N, 1):
    if L[i-1] <= L[i]:
        dp1[i] = dp1[i-1] + 1
for i in range(N-2, -1, -1):
    if L[i] >= L[i+1]:
        dp2[i] = dp2[i+1] + 1

# 그리디 적용해서 최대값 구하기
print(max(max(dp1), max(dp2)))