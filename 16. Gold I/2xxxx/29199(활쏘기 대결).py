# 링크 : https://acmicpc.net/problem/29199
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
A:list = [0]
L:list = list(map(int, input().split()))
A = A + L

# 누적합
S:list = [0 for _ in range(N+1)]
for i in range(1, N+1, 1):
    S[i] = S[i-1] + A[i]
    
# 다이나믹 프로그래밍 적용
dp:list = [0 for _ in range(N+1)]
# 보조 누적합 활용
M:list = [0 for _ in range(N+1)]

# 핵심 알고리즘입니다.(점화식)
# 보조 누적합을 이용하여 시간 복잡도 O(N^2) -> O(N)으로 개선됩니다.
for i in range(1, N+1, 1):
    M[i] = max(M[i-1], A[i] + S[i] - dp[i-1])
    dp[i] = -S[i] + M[i]
    
# 게임 이론에 따라 모든 표적의 점수는 둘 중 하나에게 반드시 한 번씩 배분됩니다.
# 즉, 선공 점수 + 후공 점수 = S[N], 선공 점수 - 후공 점수 = dp[N]이므로
# 선공 점수 = (S[N] + dp[N]) / 2가 됩니다.
result:int = (S[N] + dp[N]) // 2
print(result)