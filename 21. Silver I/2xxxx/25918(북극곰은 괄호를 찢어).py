# 링크: https://acmicpc.net/problem/25918
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
S:str = input().rstrip()

L:list = list()
maxCount:int = 0

for i in range(N):
    L.append(S[i])
    if len(L) > 1:
        if L[-1] != L[-2]:
            L.pop();L.pop()
    
    if len(L) > maxCount:
        maxCount = len(L)

if L != []:
    print(-1)
else:
    print(maxCount)