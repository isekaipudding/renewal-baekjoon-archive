# 링크: https://acmicpc.net/problem/14502
import sys
import copy
from collections import deque

input = sys.stdin.readline

directions:list = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def check_graph_range(r, c):
    if 0 <= r < N and 0 <= c < M:
        return True
    return False

def bfs(graph, wall1, wall2, wall3):
    # 주의사항: C언어에서 함수 매개변수를 사용하는 경우 포인터(주소값)이 같으므로 graph를 그대로 사용하면 원본 테이블이 수정되는 문제 발생
    # 그러므로 깊은 복사를 통해 다른 포인터의 리스트를 만드는 것이 중요!
    new_graph = copy.deepcopy(graph)
    visited:list = [[False for _ in range(M)] for _ in range(N)]
    wr1, wc1 = wall1
    wr2, wc2 = wall2
    wr3, wc3 = wall3
    # 브루트 벽 3개를 세웁니다.
    new_graph[wr1][wc1] = 1
    new_graph[wr2][wc2] = 1
    new_graph[wr3][wc3] = 1

    for i in range(N):
        for j in range(M):
            # 해당 바이러스는 퍼지기 직전입니다.
            if new_graph[i][j] == 2:
                queue = deque([(i, j)])
                visited[i][j] = True
                while queue:
                    node:tuple = queue.popleft()
                    r, c = node[0], node[1]
                    # 해당 바이러스가 당도했다!
                    visited[r][c] = True
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        # 만약 해당 바이러스가 실험실 밖에 노출되지 않을 때
                        if check_graph_range(nr, nc):
                            # 주변에 아직 감염되지 않는 칸이 있다면 그 칸은 이제 바이러스가 차지합니다.
                            if visited[nr][nc] == False and new_graph[nr][nc] == 0:
                                new_graph[nr][nc] = 2
                                queue.append((nr, nc))
                                continue
                            # 벽에 의해 막혀서 바이러스는 차지하지 못 합니다.
                            if visited[nr][nc] == False and new_graph[nr][nc] == 1:
                                visited[nr][nc] = True
                                continue
                            # 아직 다른 바이러스는 퍼트리지 못 했으니 방문 처리하면 안 됩니다.
                            if visited[nr][nc] == False and new_graph[nr][nc] == 2:
                                pass
                            
    count:int = 0
    # 벽에 의해 끝까지 안전한 칸의 개수를 세어줍니다.
    for r in range(N):
        for c in range(M):
            if new_graph[r][c] == 0:
                count += 1
    
    return count

N, M = map(int, input().split())
graph:list = [list(map(int, input().split())) for _ in range(N)]

brute_wall:list = []
for r in range(N):
    for c in range(M):
        if graph[r][c] == 0:
            brute_wall.append((r, c))
            
# 예외 처리(이론 상으로 불가능)
if len(brute_wall) < 3:
    print(-1)
    sys.exit(0)
    
result:int = 0
brute_wall_size:int = len(brute_wall)
for i in range(0, brute_wall_size - 2, 1):
    for j in range(i + 1, brute_wall_size - 1, 1):
        for k in range(j + 1, brute_wall_size, 1):
            result = max(result, bfs(graph, brute_wall[i], brute_wall[j], brute_wall[k]))
            
print(result)