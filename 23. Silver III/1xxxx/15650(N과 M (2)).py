# 링크: https://acmicpc.net/problem/15650
import sys

input = sys.stdin.readline

def backtracking(depth, line, start):
    if depth == K:
        print(*line)
        return
    for i in range(start, N+1, 1):
        if i in line:
            continue
        else:
            backtracking(depth + 1, line + [i], i)
        
N, K = map(int, input().split())

backtracking(0, [], 1)