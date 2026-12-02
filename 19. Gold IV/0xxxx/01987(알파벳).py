# 링크: https://acmicpc.net/problem/1987
import sys

input = sys.stdin.readline

# 백트래킹에 비트마스크 향기를 추가합니다.

directions:list = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def check_graph_range(r, c):
    if 0 <= r < R and 0 <= c < C:
        return True
    return False

def backtracking(r, c, visited, depth):
    global distance

    index:int = graph[r][c]
    visited |= (1 << index)
    
    # 최대 탐색 깊이에 도달하면 탐색 끝
    if distance == max_possible:
        return
    
    key:int = (visited << 10) | (r << 5) | c
    if key in memo:
        return
    memo.add(key)

    # 최대 거리 갱신
    if depth > distance:
        distance = depth
        if distance == max_possible: # 도달 즉시 종료
            return

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if check_graph_range(nr, nc):
            next:int = graph[nr][nc]
            bit:int = 1 << next
            if (visited & bit) == 0:
                backtracking(nr, nc, visited, depth + 1)

R, C = map(int, input().split())

graph:list = [[0 for _ in range(C)] for _ in range(R)]
present_mask:int = 0
for i in range(R):
    TEMP:str = input().rstrip()
    for j in range(C):
        v:int = ord(TEMP[j]) - 65
        graph[i][j] = v
        present_mask |= (1 << v)

max_possible:int = present_mask.bit_count()

memo:set = set()
distance:int = 0

backtracking(0, 0, 0, 1)
print(distance)