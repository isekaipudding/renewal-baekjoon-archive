# 링크: https://acmicpc.net/problem/17254
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
L:list = []

for _ in range(M):
    query:list = list(map(str, input().split()))
    a, b, c = int(query[0]), int(query[1]), query[2]
    L.append((a, b, c))
    
L.sort(key=lambda x:(x[1], x[0]))

result:str = ""

for i, j, k in L:
    result += k

print(result)