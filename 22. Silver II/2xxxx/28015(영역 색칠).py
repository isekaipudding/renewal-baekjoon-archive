# 링크: https://acmicpc.net/problem/28015
import sys

input = sys.stdin.readline

def count_fill(color):
    N:int = len(color)
    count:int = 1
    for i in range(1, N, 1):
        if color[i-1] != color[i]:
            count += 1
    return count // 2 + 1

row, col = map(int, input().split())

graph:list = [list(map(int, input().split())) for _ in range(row)]

result:int = 0

for r in range(row):
    L:list = []
    TEMP:list = []
    for c in range(col):
        if graph[r][c] == 0 and len(TEMP) == 0:
            continue
        if graph[r][c] == 0 and len(TEMP) > 0:
            L.append("".join(map(str, TEMP)))
            TEMP.clear()
        if graph[r][c] != 0:
            TEMP.append(graph[r][c])
    if len(TEMP) > 0:
        L.append("".join(map(str, TEMP)))

    for i in range(len(L)):
        count:int = count_fill(L[i])
        result += count
        
print(result)