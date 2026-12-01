# 링크 : https://acmicpc.net/problem/22960
import sys
from collections import deque

input = sys.stdin.readline
sys.setrecursionlimit(1 << 25)

# 이분 매칭 (Hopcroft-Karp): https://en.wikipedia.org/wiki/Hopcroft%E2%80%93Karp_algorithm#HeroSection
def hopcroft_karp(graph, N):
    pairU:list = [0] * (N + 1)
    pairV:list = [0] * (N + 1)
    distance:list = [-1] * (N + 1)

    # 미매칭 남성에서 시작하는 레벨 그래프 구성
    def bfs():
        queue = deque()
        for u in range(1, N + 1):
            if pairU[u] == 0:
                distance[u] = 0
                queue.append(u)
            else:
                distance[u] = -1

        found_augmenting = False

        while queue:
            u = queue.popleft()
            for v in graph[u]:
                w = pairV[v]
                if w != 0 and distance[w] == -1:
                    distance[w] = distance[u] + 1
                    queue.append(w)
                elif w == 0:
                    found_augmenting = True

        return found_augmenting

    # 레벨 그래프를 따라 증가 경로 탐색 및 매칭 갱신
    def dfs(u):
        for v in graph[u]:
            w = pairV[v]
            if w == 0 or (distance[w] == distance[u] + 1 and dfs(w)):
                pairU[u] = v
                pairV[v] = u
                return True
        distance[u] = -1
        return False

    matching:int = 0
    while bfs():
        for u in range(1, N + 1):
            if pairU[u] == 0 and dfs(u):
                matching += 1

    return matching, pairU, pairV

# 홀의 결혼 정리: https://en.wikipedia.org/wiki/Hall%27s_marriage_theorem
# 참고 블로그: https://mathsciforstudent.tistory.com/370
# 미매칭 남성에서 교대 BFS(U->V 비매칭 간선, V->U 매칭 간선)로 |S| > |N(S)|인 집합 S 추출
def hall_violating_set(graph, N, pairU, pairV):
    rU = [False] * (N + 1)
    rV = [False] * (N + 1)

    queue = deque()
    for u in range(1, N + 1):
        if pairU[u] == 0:
            rU[u] = True
            queue.append(('U', u))

    while queue:
        type, index = queue.popleft()
        if type == 'U':
            u = index
            for v in graph[u]:
                if pairU[u] == v:
                    continue
                if not rV[v]:
                    rV[v] = True
                    queue.append(('V', v))
        else:
            v = index
            w = pairV[v]
            if w != 0 and not rU[w]:
                rU[w] = True
                queue.append(('U', w))

    S:list = [u for u in range(1, N + 1) if rU[u]]
    return S

N, M = map(int, input().split())

graph:list = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)

# 1. 최대 이분 매칭 (완전 매칭이면 Hall 조건 성립 -> -1)
matching, pairU, pairV = hopcroft_karp(graph, N)

if matching == N:
    print(-1)
    exit(0)

# 2. Hall 조건 위배 집합 S 구성
S = hall_violating_set(graph, N, pairU, pairV)

if not S:
    print(-1)
    exit(0)

print(len(S))
print(*sorted(S))