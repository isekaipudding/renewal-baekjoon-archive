# 링크: https://acmicpc.net/problem/18353
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
L.reverse()

dp:list = [1 for _ in range(N)]

for i in range(1, N):
    for j in range(i):
        if L[i] > L[j]:
            dp[i] = max(dp[i], dp[j] + 1)
            
print(N - max(dp))