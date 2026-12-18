# 링크: https://acmicpc.net/problem/14916
import sys

input = sys.stdin.readline

dp:list = [0 for _ in range(9)]

# 동적 계획법을 설계합니다.
for i in range(1, 9, 1):
    # 초기값
    # 여기서 and로 해서 96% 반례 발생. or로 수정합니다.
    if i == 1 or i == 3:
        dp[i] = -1
        continue
    if i == 2:
        dp[i] = 1
        continue
    # 점화식
    if i & 1:
        dp[i] = dp[i-5] + 1
    else:
        dp[i] = dp[i-2] + 1
        
N:int = int(input().rstrip())
        
# 9원 이상부터는 반드시 5원 1개 이상 필요하므로 여기서 그리디 알고리즘을 적용합니다.
if N < 9:
    print(dp[N])
else:
    coin5:int = (N-4) // 5
    print(coin5 + dp[N - 5 * coin5])