# 링크: https://acmicpc.net/problem/9375
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    D:dict = {}
    
    for _ in range(N):
        name, kind = input().split()
        D[kind] = D.get(kind, 0) + 1

    result = 1
    for c in D.values():
        result *= (c + 1)

    print(result - 1) # 전부 안 입는 경우 1개 제외