# 링크: https://acmicpc.net/problem/34894
import sys

input = sys.stdin.readline

T = "UOSPC"
INF = 10**30

N:int = int(input().rstrip())
S:str = input().rstrip()
A:list = list(map(int, input().split()))

best:list = [INF for _ in range(6)]
# 초기식
best[0] = 0

# 점화식
for ch, cost in zip(S, A):
    for j in range(5, 0, -1):
        if ch == T[j-1]:
            best[j] = min(best[j], best[j-1] + cost)

result:int = best[5]
print(result if result < INF else -1)