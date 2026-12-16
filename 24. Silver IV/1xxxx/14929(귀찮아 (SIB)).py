# 링크: https://acmicpc.net/problem/14929
import sys

input = sys.stdin.readline

# 아, 주석 달기 귀찮다

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

prefix:list = [0 for _ in range(N)]
prefix[0] = L[0] ** 2

for i in range(1, N, 1):
    prefix[i] = prefix[i-1] + L[i] ** 2
    
print((sum(L) ** 2 - prefix[-1]) // 2)