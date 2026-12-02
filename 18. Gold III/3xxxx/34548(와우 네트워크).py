# 링크: https://acmicpc.net/problem/34548
import sys
from collections import defaultdict

input = sys.stdin.readline

def find(x:int) -> int:
    # 경로 압축 (반복형)
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a:int, b:int):
    global cc
    ra = find(a)
    rb = find(b)
    if ra == rb:
        return
    # union by size
    if size[ra] < size[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    size[ra] += size[rb]
    cc -= 1  # 두 컴포넌트가 하나로 합쳐졌으므로 연결 요소 수 감소

# 부스 수, 라우터 수, 축제 길이(1..T)
N, M, T = map(int, input().split())

# 시간 s별 간선 목록 저장
edges_by_time = defaultdict(list)
for _ in range(M):
    u, v, s = map(int, input().split())
    # 0-index로 바꿔서 저장
    edges_by_time[s].append((u - 1, v - 1))

# 등장한 모든 시작 시간들을 정렬
times:list = sorted(edges_by_time.keys())

# Disjoint Set Union (Union-Find)
parent:list = list(range(N))
size:list = [1 for _ in range(N)]
cc:int = N  # 현재 연결요소 개수


prev:int = 1  # 현재까지 cc가 유지된 구간의 시작 시각
result:int = 0

for s in times:
    # prev .. (s-1) 동안은 cc가 변하지 않음
    if prev < s:
        result += (s - prev) * cc

    # 이제 시각 s에서 등장하는 모든 간선을 활성화 (union)
    for (u, v) in edges_by_time[s]:
        union(u, v)

    # 다음 구간은 s부터 시작
    prev = s

# 마지막: prev .. T 구간
result += (T - prev + 1) * cc

# 출력
print(result)