# 링크: https://acmicpc.net/problem/10773
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

L:list = []

for _ in range(N):
    K:int = int(input().rstrip())
    if K:
        L.append(K)
    else:
        L.pop()

print(sum(L))