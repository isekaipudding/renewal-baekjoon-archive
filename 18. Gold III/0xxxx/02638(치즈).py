# 링크: https://acmicpc.net/problem/2638
import sys
from collections import deque

input = sys.stdin.readline

# 참고 자료: https://velog.io/@toctoce/백준-2638번-치즈

CHEESE = 1
AIR = 2
INSIDE = 3

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def check_graph_range(r, c):
    return 0 <= r < R and 0 <= c < C

def air_spread():
    while air_queue:
        r, c = air_queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if graph[nr][nc] == INSIDE:
                    graph[nr][nc] = AIR
                    air_queue.append((nr, nc))

def melt_cheese():
    targets:list = []

    for _ in range(len(cheese_queue)):
        r, c = cheese_queue.popleft()
        air_count:int = 0

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if graph[nr][nc] == AIR:
                    air_count += 1

        if air_count >= 2:
            targets.append((r, c))
        else:
            cheese_queue.append((r, c))

    for r, c in targets:
        graph[r][c] = AIR
        air_queue.append((r, c))

def bfs():
    global result
    while cheese_queue:
        air_spread()
        melt_cheese()
        result += 1

R, C = map(int, input().split())
graph:list = [list(map(int, input().split())) for _ in range(R)]

air_queue = deque()
cheese_queue = deque()

for r in range(R):
    for c in range(C):
        if graph[r][c] == 0:
            if r == 0 or r == R - 1 or c == 0 or c == C - 1:
                graph[r][c] = AIR
                air_queue.append((r, c))
            else:
                graph[r][c] = INSIDE
        else:
            graph[r][c] = CHEESE
            cheese_queue.append((r, c))

result:int = 0

bfs()

print(result)