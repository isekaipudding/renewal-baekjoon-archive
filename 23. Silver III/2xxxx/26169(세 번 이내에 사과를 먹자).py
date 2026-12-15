# 링크: https://acmicpc.net/problem/26169
import sys

input = sys.stdin.readline

def dfs(r:int, c:int, depth:int, apples:int) -> None:
    global found
    if board[r][c] == 1:
        apples += 1

    if apples >= 2:
        found = True
        return

    if depth == 3:
        return

    temp:int = board[r][c]
    board[r][c] = -1

    for i in range(4):
        nr:int = r + dr[i]
        nc:int = c + dc[i]

        if 0 <= nr < 5 and 0 <= nc < 5 and board[nr][nc] != -1:
            dfs(nr, nc, depth + 1, apples)
            if found:
                return

    board[r][c] = temp

board:list = [list(map(int, input().split())) for _ in range(5)]
start_r, start_c = map(int, input().split())

dr:tuple = (-1, 1, 0, 0)
dc:tuple = (0, 0, -1, 1)
found:bool = False

dfs(start_r, start_c, 0, 0)
print(1 if found else 0)