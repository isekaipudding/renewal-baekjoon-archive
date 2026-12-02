# 링크 : https://acmicpc.net/problem/30628
import sys

read = sys.stdin.buffer.read

token_iter = map(int, read().split())
next_int = token_iter.__next__ # next() 대신 합니다.

N:int = next_int()
M:int = next_int()
K:int = next_int()

# 가중치가 {2, 3, 6} 세 종류뿐이므로 인접 리스트를 분리해 내부 루프 분기·튜플 제거
adj2:list = [[] for _ in range(N + 1)]
adj3:list = [[] for _ in range(N + 1)]
adj6:list = [[] for _ in range(N + 1)]

for _ in range(M):
    u:int = next_int()
    v:int = next_int()
    w:int = next_int()
    if w == 2:
        adj2[u].append(v)
        adj2[v].append(u)
    elif w == 3:
        adj3[u].append(v)
        adj3[v].append(u)
    else:
        adj6[u].append(v)
        adj6[v].append(u)

# max(w) - min(w) = 4 < 12 이므로 각 상태 (u, mod 12)는 최초 방문 시점이 곧 최단 거리
visited:list = [bytearray(N + 1) for _ in range(12)]
visited[0][1] = 1
target_visit:bytearray = visited[K % 12]

# 최대 가중치가 6이므로 버킷은 8개(& 7 비트마스크)로 충분하며, deque 대신 list 사용
buckets:list = [[] for _ in range(8)]
buckets[0].append(1)

current_distance:int = 0
empty_streak:int = 0
limit:int = K - 2 # 최소 가중치가 2이므로 K - 2 초과 시점에서는 K 이하 상태 생성 불가

while current_distance <= limit and empty_streak < 8:
    index:int = current_distance & 7
    bucket:list = buckets[index]
    if not bucket:
        empty_streak += 1
        current_distance += 1
        continue

    empty_streak = 0
    buckets[index] = []

    # 1. 가중치 2 이동 (current_distance <= K - 2 이므로 항상 d2 <= K)
    d2:int = current_distance + 2
    visit:bytearray = visited[d2 % 12]
    b_append = buckets[d2 & 7].append
    for u in bucket:
        for v in adj2[u]:
            if not visit[v]:
                visit[v] = 1
                b_append(v)

    # 2. 가중치 3 이동
    d3:int = current_distance + 3
    if d3 <= K:
        visit = visited[d3 % 12]
        b_append = buckets[d3 & 7].append
        for u in bucket:
            for v in adj3[u]:
                if not visit[v]:
                    visit[v] = 1
                    b_append(v)

    # 3. 가중치 6 이동
    d6:int = current_distance + 6
    if d6 <= K:
        visit = visited[d6 % 12]
        b_append = buckets[d6 & 7].append
        for u in bucket:
            for v in adj6[u]:
                if not visit[v]:
                    visit[v] = 1
                    b_append(v)

    # (N, K % 12)에 K 이하 거리로 도달하면 즉시 종료
    if target_visit[N]:
        print("YES")
        sys.exit(0)

    current_distance += 1

print("NO")