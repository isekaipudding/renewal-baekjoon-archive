# 링크: https://acmicpc.net/problem/17144
import sys

input = sys.stdin.readline

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def check_graph_range(r, c):
    # 아 찾았다! 0 <= c < C로 해야 하는데 0 <= c < R로 해서 IndexError가 발생했구나!
    if 0 <= r < R and 0 <= c < C:
        return True
    return False

def spread_air():
    new_graph:list = [[0 for _ in range(C)] for _ in range(R)]

    for r in range(R):
        for c in range(C):
            if graph[r][c] > 0:
                dusts:int = graph[r][c] // 5
                count:int = 0

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    # 아직 그래프 체크도 안 했는데 벌써 인덱싱 할려고 하니 IndexError가 터졌구나!
                    if check_graph_range(nr, nc):
                        if graph[nr][nc] != -1:
                            new_graph[nr][nc] += dusts
                            count += 1
                
                graph[r][c] -= dusts * count
    
    for r in range(R):
        for c in range(C):
            graph[r][c] += new_graph[r][c]
            
def clean_air():
    up_r, up_c = L[0]
    prev:int = 0
    for c in range(up_c + 1, C):
        graph[up_r][c], prev = prev, graph[up_r][c]
    for r in range(up_r - 1, -1, -1):
        graph[r][C-1], prev = prev, graph[r][C-1]
    for c in range(C - 2, -1, -1):
        graph[0][c], prev = prev, graph[0][c]
    for r in range(1, up_r):
        graph[r][0], prev = prev, graph[r][0]

    down_r, down_c = L[1]
    prev:int = 0
    for c in range(down_c + 1, C):
        graph[down_r][c], prev = prev, graph[down_r][c]
    for r in range(down_r + 1, R):
        graph[r][C-1], prev = prev, graph[r][C-1]
    for c in range(C - 2, -1, -1):
        graph[R-1][c], prev = prev, graph[R-1][c]
    for r in range(R - 2, down_r, -1):
        graph[r][0], prev = prev, graph[r][0]

R, C, T = map(int, input().split())
graph:list = [list(map(int, input().split())) for _ in range(R)]

L:list = []
for r in range(R):
    if graph[r][0] == -1:
        L.append((r, 0))
        
for _ in range(T):
    spread_air()
    clean_air()
    
result:int = 0

for r in range(R):
    result += sum(graph[r])
result += 2

print(result)