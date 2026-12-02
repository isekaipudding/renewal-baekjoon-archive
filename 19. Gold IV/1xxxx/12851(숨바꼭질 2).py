# 링크: https://acmicpc.net/problem/12851
import sys
from collections import deque

input = sys.stdin.readline

# 숨바꼭질 3 소스 코드에서 응용했습니다.

MAX = 100000

def bfs(N, K):
    if N == K:
        return 0, 1 # 0초, 방법 1가지

    distance = [-1] * (MAX + 1) # 최단 시간
    count:list = [0] * (MAX + 1) # 최단 방법 수

    queue = deque([N])
    distance[N] = 0
    count[N] = 1

    while queue:
        x = queue.popleft()

        for nx in (x - 1, x + 1, x * 2):
            if 0 <= nx <= MAX:
                # 처음 방문하는 경우: 최단거리 갱신 + 방법수 복사
                if distance[nx] == -1:
                    distance[nx] = distance[x] + 1
                    count[nx] = count[x]
                    queue.append(nx)
                # 이미 최단거리로 방문된 적이 있고, 같은 깊이로 또 온 경우: 방법수 누적
                elif distance[nx] == distance[x] + 1:
                    count[nx] += count[x]

    return distance[K], count[K]

N, K = map(int, input().split())
t, ways = bfs(N, K)
print(t)
print(ways)