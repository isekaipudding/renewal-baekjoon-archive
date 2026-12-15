# 링크: https://acmicpc.net/problem/15649
import sys

input = sys.stdin.readline

def backtracking(depth, line):
    if depth == K:
        print(*line)
        return
    for i in range(1, N+1, 1):
        if i in line:
            continue
        else:
            backtracking(depth+1, line + [i])
        
N, K = map(int, input().split())

backtracking(0, [])