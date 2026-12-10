# 링크: https://acmicpc.net/problem/15666
import sys

input = sys.stdin.readline

def backtracking(depth, start_index, result):
    if depth == K:
        print(*result)
        return
    for i in range(start_index, len(A), 1):
        backtracking(depth + 1, i, result + [A[i]])

N, K = map(int, input().split())
L:list = list(map(int, input().split()))
S:set = set(L)
A = list(S)
A.sort()

# 깊이 0, index 0, 결과값 []
backtracking(0, 0, [])