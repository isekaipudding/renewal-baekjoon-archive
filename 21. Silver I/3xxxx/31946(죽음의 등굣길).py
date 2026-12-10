# 링크: https://acmicpc.net/problem/31946
import sys
from collections import deque

input = sys.stdin.readline

row:int = int(input().rstrip())
col:int = int(input().rstrip())
graph:list = [list(map(int, input().split())) for _ in range(row)]
move:int = int(input().rstrip())

# 시작/끝 칸의 값이 다르면 애초에 불가능
if graph[0][0] != graph[row - 1][col - 1]:
    print("DEAD")
    sys.exit(0)

# |dy| + |dx| <= move 인 이웃 오프셋들을 한 번만 전처리
moves = []
for dy in range(-move, move + 1):
    rem = move - abs(dy)  # 가능한 dx 범위
    for dx in range(-rem, rem + 1):
        if dy == 0 and dx == 0:
            continue
        moves.append((dy, dx))

visited:list = [[False] * col for _ in range(row)]
queue = deque([(0, 0)])
visited[0][0] = True

while queue:
    r, c = queue.popleft()

    if r == row - 1 and c == col - 1:
        print("ALIVE")
        sys.exit(0)

    base = graph[r][c]
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < row and 0 <= nc < col and not visited[nr][nc]:
            if graph[nr][nc] == base:# 같은 값일 때만 이동
                visited[nr][nc] = True
                queue.append((nr, nc))

print("DEAD")