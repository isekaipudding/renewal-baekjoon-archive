# 링크 : https://acmicpc.net/problem/25911
import sys
from collections import deque

input = sys.stdin.readline

# 지금 보니 구현 난이도 더 미쳤네

# 여러 줄에 걸쳐 들어올 수 있는 n개 정수 읽기
def read_n_ints(n:int) -> list:
    values:list = []
    while len(values) < n:
        values += list(map(int, input().split()))
    return values

# 함수형 그래프에서 사이클 정점 판별 + 각 컴포넌트의 사이클 리스트 구성
def build_cycles(N:int, x:list, indeg:list):
    in_cycle:list = [True for _ in range(N + 1)]
    queue = deque(i for i in range(1, N + 1) if indeg[i] == 0)
    while queue:
        u = queue.popleft()
        in_cycle[u] = False
        p = x[u]
        indeg[p] -= 1
        if indeg[p] == 0:
            queue.append(p)

    component_id:list = [-1 for _ in range(N + 1)] # cycle nodes only at first
    cycle_position:list = [0 for _ in range(N + 1)]
    cycles:list = []

    for i in range(1, N + 1, 1):
        if in_cycle[i] and component_id[i] == -1:
            cycle_id = len(cycles)
            current:int = i
            L:list = []
            while True:
                component_id[current] = cycle_id
                cycle_position[current] = len(L)
                L.append(current)
                current = x[current]
                if current == i:
                    break
            cycles.append(L)

    return in_cycle, component_id, cycle_position, cycles

# cycle에서 시작해 reversed_grapherse edge로 컴포넌트 id를 전체 노드로 전파
def assign_components_from_cycles(cycles:list, reversed_graph:list, component_id:list) :
    queue = deque()
    for cycle_id, cycle in enumerate(cycles):
        for cycle_node in cycle :
            queue.append(cycle_node)

    while queue:
        u = queue.popleft()
        cycle_id = component_id[u]
        for w in reversed_graph[u]:
            if component_id[w] == -1:
                component_id[w] = cycle_id
                queue.append(w)

# 각 사이클에 대해 prefix sum과 전체 길이 계산
def build_cycle_prefix(cycles:list, d:list):
    C:int = len(cycles)
    prefixes:list = [None for _ in range(C)]
    total_len:list = [0 for _ in range(C)]
    for cycle_id, cycle in enumerate(cycles):
        k:int = len(cycle)
        prefix:list = [0 for _ in range(k + 1)]
        for j, node in enumerate(cycle):
            prefix[j + 1] = prefix[j] + d[node] # node -> x[node] (다음 사이클 정점)
        prefixes[cycle_id] = prefix
        total_len[cycle_id] = prefix[k]
    return prefixes, total_len

# 사이클 방향(원래 간선 방향)으로 u -> v 거리
def distanceance_on_cycle(cycle_id:int,
    u:int,
    v:int,
    cycle_position:list,
    prefixes:list,
    total_len:list
):
    a = cycle_position[u]
    b = cycle_position[v]
    prefix = prefixes[cycle_id]
    if a <= b :
        return prefix[b] - prefix[a]
    return total_len[cycle_id] - (prefix[a] - prefix[b])

# Case1: 사이클에 떡이 1번 이상 떨어짐
def solve_component_case1(
    root:int,
    reversed_graph:list,
    d:list,
    r:list,
    visited:list,
    distance:list,
    result: list,
    cycle_move_sum:int
):
    visited[root] = True
    distance[root] = 0
    stack = [root]
    while stack :
        u = stack.pop()
        result[u] = r[u] * (distance[u] + cycle_move_sum)
        for w in reversed_graph[u] :
            if not visited[w] :
                visited[w] = True
                distance[w] = distance[u] + d[w]  # w -> x[w] 길이
                stack.append(w)

# Case2: 사이클에는 떡이 떨어지지 않음 (트리에서 '루트에 가장 가까운 떡 정점'만 고려)
def solve_component_case2(
    root:int,
    reversed_graph:list,
    d:list,
    r:list,
    visited:list,
    distance:list,
    result:list,
    appears:list,
    in_cycle:list
):
    visited[root] = True
    distance[root] = 0
    stack:list = [(root, 0)]  # (node, fm) fm: root->node 경로에서 root에 가장 가까운 떡(비사이클) 정점
    while stack:
        u, fm = stack.pop()

        if fm == 0 and appears[u] and (not in_cycle[u]):
            fm = u

        if fm == 0:
            result[u] = 0
        else:
            result[u] = r[u] * (distance[u] - distance[fm])

        for w in reversed_graph[u]:
            if not visited[w]:
                visited[w] = True
                distance[w] = distance[u] + d[w]
                stack.append((w, fm))


N:int = int(input().rstrip())

x:list = [0 for _ in range(N + 1)]
d:list = [0 for _ in range(N + 1)]
reversed_graph:list = [[] for _ in range(N + 1)]
indeg:list = [0 for _ in range(N + 1)]

for i in range(1, N + 1, 1):
    xi, di = map(int, input().split())
    x[i] = xi
    d[i] = di
    reversed_graph[xi].append(i)
    indeg[xi] += 1

r_values:list = read_n_ints(N)
r:list = [0 for _ in range(N + 1)]
for i in range(1, N + 1, 1):
    r[i] = r_values[i - 1]

M:int = int(input().rstrip())
v_list:list = read_n_ints(M)

# 런타임 전처리
in_cycle, component_id, cycle_position, cycles = build_cycles(N, x, indeg)
C:int = len(cycles)

assign_components_from_cycles(cycles, reversed_graph, component_id)
prefixes, cycle_total_len = build_cycle_prefix(cycles, d)

appears:list = [False for _ in range(N + 1)]
cycle_events:list = [[] for _ in range(C)]
for node in v_list:
    appears[node] = True
    if in_cycle[node]:
        cycle_events[component_id[node]].append(node)

# 전처리 끝난 후 메인 로직 실행
result = [0 for _ in range(N + 1)]
distance:list = [0 for _ in range(N + 1)]
visited = [False for _ in range(N + 1)]

for cycle_id in range(C):
    ev:list = cycle_events[cycle_id]
    root:int = ev[0] if ev else cycles[cycle_id][0]
    if visited[root]:
        continue

    if ev:
        cycle_move_sum:int = 0
        for j in range(len(ev) - 1) :
            cycle_move_sum += distanceance_on_cycle(cycle_id, ev[j], ev[j + 1],
                                                cycle_position, prefixes, cycle_total_len)
        solve_component_case1(root, reversed_graph, d, r, visited, distance, result, cycle_move_sum)
    else:
        solve_component_case2(root, reversed_graph, d, r, visited, distance, result, appears, in_cycle)

for i in range(1, N + 1, 1):
    print(result[i])