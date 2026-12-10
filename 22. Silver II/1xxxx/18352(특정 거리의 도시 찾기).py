# 링크: https://acmicpc.net/problem/18352
import sys
import heapq

input = sys.stdin.readline

# 다익스트라(데이크스트라) 알고리즘 기초 문제입니다.
# 다익스트라 알고리즘은 O(V^2) 시퀀스 탐색이 존재하나
# 우선순위 큐를 사용하면 O(V log V + E log V)로 해결할 수 있으므로
# 처음부터 우선순위 큐와 함께 다익스트라 알고리즘 연습을 합니다.

INF = 10 ** 18

def dijkstra():
    pq = []
    heapq.heappush(pq, (0, X))
    
    while pq:
        d, u = heapq.heappop(pq)
        
        # 이미 방문 처리되었다면 무시합니다.
        if visited[u]:
            continue
        
        # 정보 추출하기 전에 미리 방문 처리합니다.
        visited[u] = True
        
        # 인접 리스트의 해당 노드에 저장된 간선들의 정보를 추출합니다.
        for w, v in graph[u]:
            # 만약 거리가 더 좁아지면
            if d + w < distance[v]:
                # 갱신하고 우선순위 큐에 해당 정보를 저장합니다.
                distance[v] = d + w
                heapq.heappush(pq, (distance[v], v))

N, M, K, X = map(int, input().split())

visited:list = [False for _ in range(N+1)]
distance:list = [INF for _ in range(N+1)]
graph:list = [[] for _ in range(N+1)]

# 출발 지점의 거리를 0으로 설정합니다.
distance[X] = 0

for _ in range(M):
    # 출발 노드 u, 도착 노드 v
    u, v = map(int, input().split())
    graph[u].append((1, v)) # 거리 1, 도착 노드 v
    
# 다익스트라 함수 실행
dijkstra()

result:list = []
for i in range(N+1):
    if distance[i] == K:
        result.append(i)
        
# 예외 처리
if len(result) == 0:
    print(-1)
    sys.exit(0)
    
print("\n".join(map(str, result)))