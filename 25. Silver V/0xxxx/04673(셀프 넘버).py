# 링크: https://acmicpc.net/problem/4673
import sys

input = sys.stdin.readline

N:int = 10000

visited:list = [False for _ in range(N+1)]

for i in range(1, N+1, 1):
    d_n:int = i
    TEMP:str = str(i)
    for j in range(len(TEMP)):
        d_n += int(TEMP[j])
    
    if 1 <= d_n <= N:
        visited[d_n] = True
        
for i in range(1, N+1, 1):
    if not visited[i]:
        print(i)