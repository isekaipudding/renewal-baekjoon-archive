# 링크: https://acmicpc.net/problem/17390
import sys

input = sys.stdin.readline

N, Q = map(int, input().split())
L:list = list(map(int, input().split()))

L.sort()

prefix:list = [0 for _ in range(N+1)]

for i in range(N):
    prefix[i+1] = prefix[i] + L[i]
    
for _ in range(Q):
    a, b = map(int, input().split())
    print(prefix[b] - prefix[a - 1])