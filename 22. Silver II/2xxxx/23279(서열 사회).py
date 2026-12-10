# 링크: https://acmicpc.net/problem/23279
import sys
from collections import deque

input = sys.stdin.readline

N, K = map(int, input().split())
for _ in range(K):
    queue = deque(list(map(int, input().split())))
    queue.popleft()
    L:list = list(queue)
    L.sort()
    result:list = [L[i] + (i+1) for i in range(len(L))]
    print(" ".join(map(str, result)))