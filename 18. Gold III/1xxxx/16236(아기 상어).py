# 링크: https://acmicpc.net/problem/16236
import sys
from collections import deque

input = sys.stdin.readline

# 구현하기 더럽게 힘드네.

INF = 10 ** 9

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def check_graph_range(row, col):
    if 0 <= row < N and 0 <= col < N:
        return True
    return False

def bfs(start_row:int, start_col:int, shark_size:int) -> tuple[int, int, int]:
    queue:deque = deque([(start_row, start_col, 0)])
    visited:list = [[False for _ in range(N)] for _ in range(N)]
    visited[start_row][start_col] = True
    
    candidates:list = []
    min_distance:int = INF
    
    while queue:
        r, c, distance = queue.popleft()
        
        if distance >= min_distance:
            continue
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if check_graph_range(nr, nc):
                if not visited[nr][nc]:
                    # 1. 아기 상어는 자기보다 큰 물고기가 있는 칸은 지나갈 수 없음
                    if graph[nr][nc] <= shark_size:
                        visited[nr][nc] = True
                        
                        # 2. 먹을 수 있는 물고기(0보다 크고 상어보다 작음)
                        if 0 < graph[nr][nc] < shark_size:
                            min_distance = distance + 1
                            candidates.append((distance + 1, nr, nc))
                        # 3. 지나갈 수는 있지만 먹지는 못하는 칸 (빈 칸이거나 크기가 같음)
                        else:
                            queue.append((nr, nc, distance + 1))
                        
    if not candidates:
        return None
    candidates.sort()
    return candidates[0]

N:int = int(input().rstrip())
graph:list = []

# 그래프 정보 입력하기
for _ in range(N):
    graph.append(list(map(int, input().split())))
    
# 브루트 포스 알고리즘으로 아기 상어 위치를 찾아낸다.
shark_row, shark_col = 0, 0
for r in range(N):
    for c in range(N):
        if graph[r][c] == 9:
            shark_row, shark_col = r, c
            graph[r][c] = 0
            
# 상어의 초기 상태 설정
current_size:int = 2
eaten_count:int = 0
total_time:int = 0

while True:
    target:list = bfs(shark_row, shark_col, current_size)
    
    if target is None:
        break
    
    distance, target_row, target_col = target
    
    total_time += distance
    shark_row, shark_col = target_row, target_col
    graph[shark_row][shark_col] = 0
    eaten_count += 1
    
    if eaten_count == current_size:
        current_size += 1
        eaten_count = 0
        
print(total_time)