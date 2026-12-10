# 링크: https://acmicpc.net/problem/16931
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
graph:list = []

for _ in range(N):
    graph.append(list(map(int, input().split())))
    
# 상, 하
result:int = 2 * N * M

# 전
for j in range(M):
    TEMP:int = 0
    for i in range(N):
        if graph[i][j] > TEMP:
            result += graph[i][j] - TEMP
        TEMP = graph[i][j]
        
# 후
for j in range(M):
    TEMP:int = 0
    for i in range(N-1, -1, -1):
        if graph[i][j] > TEMP:
            result += graph[i][j] - TEMP
        TEMP = graph[i][j]

# 좌
for i in range(N):
    TEMP:int = 0
    for j in range(M):
        if graph[i][j] > TEMP:
            result += graph[i][j] - TEMP
        TEMP = graph[i][j]

# 우
for i in range(N):
    TEMP:int = 0
    for j in range(M-1, -1, -1):
        if graph[i][j] > TEMP:
            result += graph[i][j] - TEMP
        TEMP = graph[i][j]

print(result)