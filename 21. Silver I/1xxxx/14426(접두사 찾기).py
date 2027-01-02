# 링크: https://acmicpc.net/problem/14426
import sys
from bisect import bisect_left

input = sys.stdin.readline

N, M = map(int, input().split())
A:list = [input().rstrip() for _ in range(N)]
A.sort()

result:int = 0
for _ in range(M):
    Q:str = input().rstrip()
    index:int = bisect_left(A, Q)
    if index < N and A[index].startswith(Q):
        result += 1

print(result)