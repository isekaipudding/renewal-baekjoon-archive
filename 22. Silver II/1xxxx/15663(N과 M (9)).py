# 링크: https://acmicpc.net/problem/15663
import sys

input = sys.stdin.readline

S = set()

def backtracking(depth, index):
    if depth == K:
        item:tuple = tuple(L[i] for i in index)
        S.add(item)
        return
    for i in range(N):
        if i in index:
            continue
        backtracking(depth + 1, index + [i])

N, K = map(int, input().split())
L:list = list(map(int, input().split()))
L.sort()

backtracking(0, [])

result:list = sorted(S) # 튜플의 리스트, 사전식 정렬

out_lines:list = []
for item in result:
    out_lines.append(" ".join(map(str, item)))
print("\n".join(out_lines))