# 링크: https://acmicpc.net/problem/12852
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

dp:list = [[] for _ in range(N+1)]

# 초기식
dp[0], dp[1] = [], [1]

# 점화식
for i in range(2, N+1, 1):
    L:list = [[i] + dp[i-1]]
    if i % 2 == 0:
        L.append([i] + dp[i//2])
    if i % 3 == 0:
        L.append([i] + dp[i//3])
    L.sort(key=lambda x:len(x))
    dp[i] = L[0]
    
print(len(dp[N]) - 1)
print(*dp[N])