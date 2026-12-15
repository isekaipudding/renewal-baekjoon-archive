# 링크: https://acmicpc.net/problem/15655
import sys

input = sys.stdin.readline

def backtracking(depth, index, start):
    if depth == K:
        print(" ".join(map(str, [L[i] for i in index])))
        return
    for i in range(start, N, 1):
        if i in index:
            continue
        backtracking(depth + 1, index + [i], i)

N, K = map(int, input().split())
L:list = list(map(int, input().split()))
L.sort()

backtracking(0, [], 0)