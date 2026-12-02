# 링크 : https://acmicpc.net/problem/16933
import sys
from collections import deque

input = sys.stdin.readline

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def bfs(maze:list, row:int, col:int, K:int) -> int:
    queue:deque = deque()
    
    # 큐에 저장되는 데이터: (행, 열, 부순 벽의 개수, 현재 거리)
    queue.append((0, 0, 0, 1))
    
    # K개까지 부술 수 있으므로 상태의 크기는 K+1이 됩니다.
    visited:list = [[[False for _ in range(K + 1)] for _ in range(col)] for _ in range(row)]
    visited[0][0][0] = True
    
    while queue:
        r, c, status, dist = queue.popleft()
        
        # 도착했을 경우
        if r == row - 1 and c == col - 1:
            return dist
            
        # 낮인지 밤인지 판별 (시작 거리가 1이므로 홀수면 낮, 짝수면 밤)
        day:bool = (dist % 2 != 0)
        need_wait:bool = False
        
        # 상하좌우 주변 칸 탐색
        for dr, dc in directions:
            nr:int = r + dr
            nc:int = c + dc
            
            if 0 <= nr < row and 0 <= nc < col:
                # 벽이 아니고 방문하지 않았을 경우 (낮/밤 상관없이 이동)
                if maze[nr][nc] == 0 and visited[nr][nc][status] == False:
                    visited[nr][nc][status] = True
                    queue.append((nr, nc, status, dist + 1))
                    
                # 벽을 만났고 아직 벽을 K개 미만으로 부수었을 경우
                if maze[nr][nc] == 1 and status < K and visited[nr][nc][status + 1] == False:
                    if day:
                        # 낮이면 벽을 부수고 이동
                        visited[nr][nc][status + 1] = True
                        queue.append((nr, nc, status + 1, dist + 1))
                    else:
                        # 밤이면 당장 부술 수 없으므로 제자리 대기 플래그를 켭니다.
                        need_wait = True
                        
        # 밤이라서 부수지 못한 벽이 존재한다면, 제자리에서 다음 날(낮)이 될 때까지 대기
        if need_wait:
            # 제자리에 머무는 것이므로 visited 배열을 새로 갱신하지 않습니다.
            queue.append((r, c, status, dist + 1))
            
    return -1

row, col, K = map(int, input().split())
maze:list = []

for i in range(row):
    numbers:str = input().rstrip()
    L:list = [0 for _ in range(col)]
    for j in range(len(numbers)):
        L[j] = int(numbers[j])
    maze.append(L)

# BFS 실행 및 결과 출력
result:int = bfs(maze, row, col, K)
print(result)