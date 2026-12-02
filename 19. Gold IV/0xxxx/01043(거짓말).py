# 링크: https://acmicpc.net/problem/1043
import sys

input = sys.stdin.readline

def find(u):
    if parent[u] == u:
        return u
    parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    u = find(u)
    v = find(v)

    if u != v:
        if rank[u] > rank[v]:
            parent[u] = v
        elif rank[u] < rank[v]:
            parent[v] = u
        else:
            parent[v] = u
            rank[u] += 1

    if u in S or v in S:
        S.add(u)
        S.add(v)

N, M = map(int, input().split())
S:set = set(list(map(int, input().split()))[1:])
L:list = [list(map(int, input().split())) for _ in range(M)]

if len(S) == 0:
    print(M)
    sys.exit()

parent:list = [i for i in range(N + 1)]
rank:list = [1 for _ in range(N + 1)]

for party in L:
    for i in range(1, party[0]):
        union(party[i], party[i + 1])

result:int = 0
for party in L:
    ok:bool = True
    for i in range(len(party) - 1):
        if find(party[i + 1]) in S:
            ok = False
            break
    if ok:
        result += 1

print(result)