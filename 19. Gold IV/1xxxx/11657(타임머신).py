# 링크: https://acmicpc.net/problem/11657
import sys

input = sys.stdin.readline

# 벨만 포드 알고리즘 기초 문제입니다.
# 벨만 포드 알고리즘은 단방향 그래프에서 음수가 포함될 때 사용 가능합니다.

INF = 10 ** 18

N, M = map(int, input().split())
edges:list = []

# 그래프 정보 입력
for _ in range(M):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))
    
# 거리 리스트(혹은 dp 리스트)를 선언합니다.
distance:list = [INF for _ in range(N+1)]
# 1번 도시에서 출발하니 1번 도시의 거리값을 0으로 초기화
# 혹은 벨만 포드 알고리즘은 dp의 일종이므로 초기식을 다음과 같이 세울 수 있어요.
distance[1] = 0

# N-1번 순회하여 탐색합니다.
# 혹은 벨만 포드는 dp의 일종이므로 점화식을 세웁니다.
for _ in range(N-1):
    updated:bool = False
    
    for u, v, w in edges:
        if distance[u] == INF:
            continue
        if distance[u] + w < distance[v]:
            distance[v] = distance[u] + w
            updated = True
    
    if not updated:
        break
    
# 음수 사이클이 존재하는지 확인합니다.
# 만약 존재하면 이는 무한히 거리값이 감소하므로 최단 거리가 정의되지 않습니다.
for u, v, w in edges:
    if distance[u] == INF:
        continue
    if distance[u] + w < distance[v]:
        print(-1)
        sys.exit(0)
        
# 결과 출력하기
for city in range(1, N+1, 1):
    # 시작 도시는 제외
    if city == 1:
        continue
    if distance[city] == INF:
        print(-1)
    else:
        print(distance[city])