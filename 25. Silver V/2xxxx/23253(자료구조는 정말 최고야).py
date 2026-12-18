# 링크: https://acmicpc.net/problem/23253
import sys

input = sys.stdin.readline

N, M = map(int, input().split())

query:list = []
for _ in range(M):
    i = int(input().rstrip())
    query.append(list(map(int, input().split())))

for i in range(M):
    stack:list = query[i]
    before, after = stack.pop(), 0
    while stack:
        after = stack.pop()
        if after < before:
            print("No")
            sys.exit(0)
        before = after
        
print("Yes")