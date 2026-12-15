# 링크: https://acmicpc.net/problem/15651
import sys

input = sys.stdin.readline

def dfs(depth, line):
    if depth == K:
        print(*line)
        return
    for i in range(1, N+1, 1):
        dfs(depth + 1, line + [i])
        
N, K = map(int, input().split())

dfs(0, [])