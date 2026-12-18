# 링크: https://acmicpc.net/problem/2167
import sys

input = sys.stdin.readline

R, C = map(int, input().split())
graph:list = [[0 for _ in range(C+1)] for _ in range(R+1)]

for i in range(1, R+1, 1):
    L:list = list(map(int, input().split()))
    for j in range(1, len(L)+1, 1):
        graph[i][j] = L[j-1]
        
prefix:list = [[0 for _ in range(C+1)] for _ in range(R+1)]

for i in range(1, R+1, 1):
    for j in range(1, C+1, 1):
        prefix[i][j] = prefix[i][j-1] + graph[i][j]
    for j in range(1, C+1, 1):
        prefix[i][j] += prefix[i-1][j]
        
T:int = int(input().rstrip())

for _ in range(T):
    r1, c1, r2, c2 = map(int, input().split())
    print(prefix[r2][c2] - prefix[r1-1][c2] - prefix[r2][c1-1] + prefix[r1-1][c1-1])