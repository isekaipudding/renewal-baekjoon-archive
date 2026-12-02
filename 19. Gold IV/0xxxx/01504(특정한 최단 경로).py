# 링크: https://acmicpc.net/problem/1504
import sys
import heapq

input = sys.stdin.readline

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    heap = [(0, start)]  # (거리, 노드)

    while heap:
        current_distance, current_node = heapq.heappop(heap)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))

    return distances

# 입력 구문
NODE_QUANTITY, EDGE_QUANTITY = map(int, input().split())

# 그래프 초기화
graph = {i: [] for i in range(1, NODE_QUANTITY + 1)}

# 간선 입력
for _ in range(EDGE_QUANTITY):
    NODE_A, NODE_B, EDGE_VALUE = map(int, input().split())
    graph[NODE_A].append((NODE_B, EDGE_VALUE))
    graph[NODE_B].append((NODE_A, EDGE_VALUE))

# 포함할 두 노드 입력
INCLUDE_NODE_A, INCLUDE_NODE_B = map(int, input().split())

# 출발점(1번 노드)에서 INCLUDE_NODE_A -> INCLUDE_NODE_B를 거쳐 NODE_QUANTITY로 하는 최단 경로 계산
distances_from_start = dijkstra(graph, 1)
distances_from_a = dijkstra(graph, INCLUDE_NODE_A)
distances_from_b = dijkstra(graph, INCLUDE_NODE_B)

# 1 -> INCLUDE_NODE_A -> INCLUDE_NODE_B -> NODE_QUANTITY
total_path_1 = distances_from_start[INCLUDE_NODE_A] + distances_from_a[INCLUDE_NODE_B] + distances_from_b[NODE_QUANTITY]

# 1 -> INCLUDE_NODE_B -> INCLUDE_NODE_A -> NODE_QUANTITY (두 노드의 순서도 고려)
total_path_2 = distances_from_start[INCLUDE_NODE_B] + distances_from_b[INCLUDE_NODE_A] + distances_from_a[NODE_QUANTITY]

# 최종 결과를 비교하여 최단 경로를 찾음
shortest_path_length = min(total_path_1, total_path_2)

# 결과 출력
print(shortest_path_length if shortest_path_length != float('inf') else -1)