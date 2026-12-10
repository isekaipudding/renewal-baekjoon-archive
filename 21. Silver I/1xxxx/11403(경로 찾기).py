# 링크: https://acmicpc.net/problem/11403
import sys

input = sys.stdin.readline

INF = 10 ** 18

def floyd():
    # 초기식
    for i in range(N):
        for j in range(N):
            # 거리값은 1로 고정
            if graph[i][j] == 1:
                distance[i][j] = 1
    # 점화식
    for k in range(N):
        for i in range(N):
            for j in range(N):
                distance[i][j] = min(distance[i][j], distance[i][k] + distance[k][j])

N:int = int(input().rstrip())
graph:list = [list(map(int, input().split())) for _ in range(N)]
distance:list = [[INF for _ in range(N)] for _ in range(N)]

floyd()

result:list = [[0 for _ in range(N)] for _ in range(N)]
for i in range(N):
    for j in range(N):
        if distance[i][j] != INF:
            result[i][j] = 1

for i in range(N):
    print(" ".join(map(str, result[i])))