# 링크: https://acmicpc.net/problem/1647
import sys

input = sys.stdin.readline

def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]

def union(parent, a, b):
    a:int = find(parent, a)
    b:int = find(parent, b)
    
    if a < b:
        parent[b] = a
    else:
        parent[a] = b
        
# N: 집의 개수, M: 길의 개수
N, M = map(int, input().split())

# 모든 간선 정보를 담을 리스트
graph:list = []
for _ in range(M):
    u, v, cost = map(int, input().split())
    graph.append((cost, u, v))

# 간선을 비용 순으로 오름차순 정렬
graph.sort()

parent:list = [i for i in range(N + 1)]

total_cost:int = 0
max_edge:int = 0

# 크루스칼 알고리즘 수행
for cost, u, v in graph:
    if find(parent, u) != find(parent, v):
        union(parent, u, v)
        total_cost += cost
        # MST에 포함되는 간선 중 가장 마지막(비싼) 간선을 기록
        max_edge = cost

# 전체 MST 비용에서 가장 비싼 간선 비용을 제외하여 마을을 둘로 분할
print(total_cost - max_edge)