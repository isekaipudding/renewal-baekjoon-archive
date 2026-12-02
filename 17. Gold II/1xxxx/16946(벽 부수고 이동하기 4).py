# 링크 : https://acmicpc.net/problem/16946
import sys
from collections import deque

input = sys.stdin.readline

# 방향 벡터 : 상, 하, 좌, 우
directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs(start_r:int, start_c:int, group_id:int) -> int:
    queue:deque = deque()
    queue.append((start_r, start_c))
    
    visited[start_r][start_c] = True
    group_grid[start_r][start_c] = group_id
    count:int = 1 # 현재 그룹에 속한 0의 개수
    
    while queue:
        r, c = queue.popleft()
        
        # 상하좌우 주변 칸 탐색
        for dr, dc in directions:
            nr:int = r + dr
            nc:int = c + dc
            
            if 0 <= nr < row and 0 <= nc < col:
                # 벽이 아니고 방문하지 않은 0이라면 같은 그룹으로 편입
                if maze[nr][nc] == 0 and visited[nr][nc] == False:
                    visited[nr][nc] = True
                    group_grid[nr][nc] = group_id
                    queue.append((nr, nc))
                    count += 1
                    
    return count

row, col = map(int, input().split())
maze:list = []

for i in range(row):
    numbers:str = input().rstrip()
    L:list = [0 for _ in range(col)]
    for j in range(len(numbers)):
        L[j] = int(numbers[j])
    maze.append(L)

# 1. 빈 칸(0)들을 그룹화하기 위한 배열 및 딕셔너리
visited:list = [[False for _ in range(col)] for _ in range(row)]
group_grid:list = [[-1 for _ in range(col)] for _ in range(row)]
group_size:dict = {}
current_group_id:int = 0

# 2. 모든 0에 대해 BFS를 돌아 그룹 ID와 그 크기(영역의 넓이)를 기록합니다.
for i in range(row):
    for j in range(col):
        if maze[i][j] == 0 and visited[i][j] == False:
            size:int = bfs(i, j, current_group_id)
            group_size[current_group_id] = size
            current_group_id += 1

# 3. 벽(1) 위치에서 상하좌우의 빈 칸 그룹 크기를 합산합니다.
for r in range(row):
    for c in range(col):
        if maze[r][c] == 1:
            adjacent_groups:set = set()
            
            for dr, dc in directions:
                nr:int = r + dr
                nc:int = c + dc
                
                if 0 <= nr < row and 0 <= nc < col:
                    if maze[nr][nc] == 0:
                        # 인접한 0의 그룹 ID를 set에 넣어 중복 합산을 방지합니다.
                        adjacent_groups.add(group_grid[nr][nc])
                        
            # 자기 자신(허문 벽 1칸) 포함하여 합산 시작
            total_spaces:int = 1
            for gid in adjacent_groups:
                total_spaces += group_size[gid]
                
            # 이건 write로 하는 것이 더 좋아 보입니다.
            # 정답은 10으로 나눈 나머지 출력
            sys.stdout.write(str(total_spaces % 10))
        else:
            sys.stdout.write("0")
    sys.stdout.write("\n")