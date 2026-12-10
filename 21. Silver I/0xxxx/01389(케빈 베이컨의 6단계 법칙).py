# 링크: https://acmicpc.net/problem/1389
import sys

input = sys.stdin.readline

INF = 10 ** 18

def floyd():
    # 초기식
    for u in range(1, N+1, 1):
        distance[u][u] = 0
        for w, v in graph[u]:
            distance[u][v] = w
    # 점화식
    for k in range(1, N+1, 1):
        for i in range(1, N+1, 1):
            for j in range(1, N+1, 1):
                distance[i][j] = min(distance[i][j], distance[i][k] + distance[k][j])

N, M = map(int, input().split())
graph:list = [[] for _ in range(N+1)]
distance:list = [[INF for _ in range(N+1)] for _ in range(N+1)]

# 무방향 그래프이고 거리값은 1로 고정
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append((1, v))
    graph[v].append((1, u))
    
floyd()
    
result:list = []
for i in range(1, N+1, 1):
    bacon:int = 0
    for j in range(1, N+1, 1):
        if 0 < distance[i][j] < INF:
            bacon += distance[i][j]
    result.append((i, bacon))
    
result.sort(key=lambda x: (x[1], x[0]))
print(result[0][0])