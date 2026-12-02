# 링크 : https://acmicpc.net/problem/32847
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 21)

n, m, k = map(int, input().split())

# DSU용 배열
parent:list = list(range(n + 1))
size:list = [1 for _ in range(n + 1)]

# 유니온 파인드
def find(x:int) -> int:
    # 경로 압축 + while 최적화
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a: int, b: int) -> None:
    a = find(a)
    b = find(b)
    if a == b:
        return
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]

# 방향 그래프의 인접 리스트 (out-edge만 저장)
graph:list = [[] for _ in range(n + 1)]

# 그래프 정보 입력
for _ in range(m):
    x, y = map(int, input().split())
    # 한쪽이라도 "같이 하고 싶다"면 같은 컴포넌트로 묶는다 (무방향 union)
    union(x, y)
    # 방향 정보는 그대로 보존 (나중에 out-degree 확인용)
    graph[x].append(y)

# 각 정점의 루트 및 컴포넌트 크기 계산
root_of = [0] * (n + 1)
component_size = [0] * (n + 1)
for i in range(1, n + 1):
    r = find(i)
    root_of[i] = r
    component_size[r] += 1

# 각 컴포넌트가 "완전 양방향 그래프" 조건을 만족하는지 검사
component_ok = [True for _ in range(n + 1)]
for u in range(1, n + 1):
    r = root_of[u]
    s = component_size[r]
    # 컴포넌트 크기가 s면, 완전 양방향 그래프에서는
    # u가 나머지 s-1명 모두에게 out-edge를 가져야 함
    if s > 0 and len(graph[u]) != s - 1:
        component_ok[r] = False

# 조건을 만족하면서 크기가 정확히 k인 컴포넌트를 센다
result:int = 0
for r in range(1, n + 1):
    if parent[r] == r and component_ok[r] and component_size[r] == k:
        result += 1

print(result)