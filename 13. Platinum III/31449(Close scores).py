# 링크 : https://acmicpc.net/problem/31449
import sys

input = sys.stdin.readline
sys.setrecursionlimit(1 << 20)

# 분리 집합 클래스
class DSU:
    def __init__(self, n):
        self.p = list(range(n + 1))
        self.sz = [1] * (n + 1)

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        a = self.find(a); b = self.find(b)
        if a == b: return
        if self.sz[a] < self.sz[b]:
            a, b = b, a
        self.p[b] = a
        self.sz[a] += self.sz[b]

N, M = map(int, input().split())

X:list[int] = [0 for _ in range(M)]
Y:list[int] = [0 for _ in range(M)]
deg:list[int] = [0 for _ in range(N + 1)]

dsu:DSU = DSU(N)

for i in range(M):
    a, b = map(int, input().split())
    X[i] = a
    Y[i] = b
    deg[a] += 1
    deg[b] += 1
    dsu.union(a, b)
 
odds:dict[int, list[int]] = {}

for v in range(1, N + 1, 1):
    if deg[v] % 2 == 1 :
        r:int = dsu.find(v)
        if r not in odds:
            odds[r] = []
        odds[r].append(v)

U:list[int] = X[:]
V:list[int] = Y[:]
is_dummy:list[bool] = [False] * M

for r, L in odds.items():
    for j in range(0, len(L), 2):
        a2:int = L[j]
        b2:int = L[j + 1]
        U.append(a2)
        V.append(b2)
        is_dummy.append(True)

E:int = len(U)

adjacency:list[list[tuple[int, int]]] = [[] for _ in range(N + 1)]

for eid in range(E):
    ua:int = U[eid]
    vb:int = V[eid]
    adjacency[ua].append((vb, eid))
    adjacency[vb].append((ua, eid))

used:list[bool] = [False for _ in range(E)]
pointer:list[int] = [0 for _ in range(N + 1)]
winner_from:list[int] = [0 for _ in range(E)]

for s in range(1, N + 1, 1):
    while pointer[s] < len(adjacency[s]) and used[adjacency[s][pointer[s]][1]] :
        pointer[s] += 1
    if pointer[s] == len(adjacency[s]):
        continue

    stack:list[int] = [s]
    st_edge:list[int] = []

    while stack:
        current:int = stack[-1]
        while pointer[current] < len(adjacency[current]) and used[adjacency[current][pointer[current]][1]]:
            pointer[current] += 1

        if pointer[current] == len(adjacency[current]):
            stack.pop()
            if st_edge:
                st_edge.pop()
            continue

        to, edge_id = adjacency[current][pointer[current]]
        pointer[current] += 1

        if used[edge_id]:
            continue

        used[edge_id] = True
        winner_from[edge_id] = current
        stack.append(to)
        st_edge.append(edge_id)

for k in range(M):
    print(winner_from[k])