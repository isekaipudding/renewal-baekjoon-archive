# 링크: https://acmicpc.net/problem/34804
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
L = []

for _ in range(N):
    A = list(map(int, input().split()))
    TEMP = 0
    if A == [0]:
        L.append(TEMP)
        continue
    for i in range(1, len(A), 1):
        TEMP += 1 << (A[i] - 1)
    L.append(TEMP)
    
before = len(L)
after = len(list(set(L)))

if before != after:
    print(-1)
else:
    result = [0 for _ in range(M)]
    for i in range(M):
        result[i] = 1 << i
    print(*result)