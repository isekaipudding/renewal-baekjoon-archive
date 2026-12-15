# 링크: https://acmicpc.net/problem/15654
import sys

input = sys.stdin.readline

def backtracking(depth, line):
    if depth == K:
        print(*line)
        return
    for i in range(0, N, 1):
        if L[i] in line:
            continue
        else:
            backtracking(depth + 1, line + [L[i]])
        
N, K = map(int, input().split())
L:list = list(map(int, input().split()))
L.sort()

backtracking(0, [])