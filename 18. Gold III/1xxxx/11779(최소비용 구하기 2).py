# 링크: https://acmicpc.net/problem/11779
import sys
import heapq # 우선순위 큐를 사용하기 위한 heapq 모듈 임포트

input=sys.stdin.readline

def dijkstra(graph, start, end):
    # 그래프의 각 노드까지의 최소 거리 초기화 (무한대로 설정)
    distances = {node: float('inf') for node in graph}
    distances[start] = 0  # 시작 노드는 0으로 초기화

    # 우선순위 큐 생성 (거리, 노드)
    priority_queue = [(0, start)]
    
    # 경로 복원을 위한 부모 테이블 초기화
    parent = {node: None for node in graph}

    # 우선순위 큐가 빌 때까지 반복
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)  # 거리가 가장 짧은 노드를 꺼냄
        
        # 이미 기록된 거리보다 현재 거리 더 짧다면 무시
        if current_distance > distances[current_node]:
            continue
        
        # 현재 노드의 이웃 노드를 탐색
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight  # 현재 노드까지의 거리 + 간선 가중치
            
            # 새로운 거리로 갱신할 수 있는지 확인
            if distance < distances[neighbor]:
                distances[neighbor] = distance  # 최단 거리 갱신
                parent[neighbor] = current_node  # 부모 노드 갱신
                heapq.heappush(priority_queue, (distance, neighbor))  # 우선순위 큐에 추가

    # 경로 복원
    path = []  # 최단 경로 저장할 리스트
    node = end  # 도착 노드부터 시작하여 경로를 역추적
    while node is not None:
        path.append(node)  # 노드를 경로에 추가
        node = parent[node]  # 부모 노드로 이동
    
    path.reverse()  # 최단 경로를 올바른 순서로 뒤집기
    return path, distances[end]  # 경로와 최소 거리 반환


N:int = int(input().rstrip())  # 노드의 개수 입력
M:int = int(input().rstrip())  # 간선의 개수 입력

graph:dict = {i: [] for i in range(1, N + 1)}  # 그래프 초기화 (인접 리스트 형태)

# 간선 정보 입력
for _ in range(M):
    A, B, edge_value = map(int, input().split())
    graph[A].append((B, edge_value))  # A -> B 방향으로 간선 추가

start, end = map(int, input().split())

# 다익스트라 알고리즘 실행
path, minimum_cost = dijkstra(graph, start, end)

# 결과 출력
print(minimum_cost)
print(len(path))
print(" ".join(map(str, path)))  # 경로 출력 (공백으로 구분)