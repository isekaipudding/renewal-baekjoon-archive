# 링크: https://acmicpc.net/problem/2156
import sys

input = sys.stdin.readline

# 계단 오르기(2579번) 응용 문제입니다.
# 계단 오르기는 맨 마지막 원소를 무조건 포함해야 한다면
# 포도주 시식은 맨 마지막 원소를 포함 안 해도 됩니다.

N:int = int(input().rstrip())
L:list = [0]
for _ in range(N):
    L.append(int(input().rstrip()))
    
dp:list = [0 for _ in range(N+1)]

# 초기식 + 예외 처리
dp[0] = 0
dp[1] = L[1]
if N == 1:
    print(dp[1])
    sys.exit(0)
dp[2] = L[1] + L[2]
if N == 2:
    print(dp[2])
    sys.exit(0)

# 점화식
for i in range(3, N+1, 1):
    # 여기서 dp[i-1]를 제외한다면 계단 오르기 점화식이 됩니다.
    dp[i] = max(dp[i-1], dp[i-2] + L[i], dp[i-3] + L[i] + L[i-1])

print(dp[N])