# 링크 : https://acmicpc.net/problem/15554
import sys

input = sys.stdin.readline

INF = 10 ** 30

N:int = int(input().rstrip())
L:list = [list(map(int, input().split())) for _ in range(N)]

L.sort(key=lambda x: x[0])

prefix:int = 0
best:int = -INF
result:int = -INF

for i in range(len(L)):
    a, b = L[i][0], L[i][1]
    
    best = max(best, a - prefix)
    prefix += b
    
    result = max(result, prefix - a + best)

print(result)