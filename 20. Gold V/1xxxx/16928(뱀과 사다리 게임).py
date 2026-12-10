# 링크: https://acmicpc.net/problem/16928
import sys
import heapq

input = sys.stdin.readline

INF = 10 ** 18

def dijkstra():
    pq = []
    heapq.heappush(pq, (0, 1)) # (거리, 노드)
    distance[1] = 0

    while pq:
        d, u = heapq.heappop(pq)
        if d != distance[u]:
            continue # 이미 더 좋은 값으로 갱신된 상태면 무시

        if u == 100:
            return # 100번 칸까지 최단 거리 확정

        for w, v in graph[u]:
            nd = d + w
            if nd < distance[v]:
                distance[v] = nd
                heapq.heappush(pq, (nd, v))

N, M = map(int, input().split())

# 사다리/뱀 정보
jump:list = [0 for _ in range(101)]
for _ in range(N + M):
    u, v = map(int, input().split())
    jump[u] = v

# 그래프 구성
graph:list = [[] for _ in range(101)]

for i in range(1, 101):
    for d in range(1, 7):
        j = i + d
        if j > 100:
            continue
        # j 칸에 사다리나 뱀이 있으면, 그 칸으로 이동한 뒤 바로 jump
        if jump[j] != 0:
            to = jump[j]
        else:
            to = j
        graph[i].append((1, to))  # 주사위 한 번 = 비용 1

distance:list = [INF for _ in range(101)]

dijkstra()

print(distance[100])