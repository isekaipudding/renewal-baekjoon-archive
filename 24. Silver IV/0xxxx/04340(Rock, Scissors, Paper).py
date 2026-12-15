# 링크: https://acmicpc.net/problem/4340
import sys

input = sys.stdin.buffer.readline

# predator[x] = x를 이기는 문자(ASCII)
predator = [0] * 256
predator[ord('R')] = ord('P') # P beats R
predator[ord('S')] = ord('R') # R beats S
predator[ord('P')] = ord('S') # S beats P

t:int = int(input().rstrip())

for case in range(t):
    r, c, n = map(int, input().split())

    grid:list = []
    for _ in range(r):
        grid.append(bytearray(input().strip())) # 각 칸은 ASCII int

    for day in range(n):
        # C 레벨에서 빠르게 복사
        new_grid:list = [bytearray(row) for row in grid]
        changed:bool = False

        for i in range(r):
            row = grid[i]
            new_row = new_grid[i]

            up = grid[i - 1] if i > 0 else None
            down = grid[i + 1] if i + 1 < r else None

            for j in range(c):
                current = row[j]
                win = predator[current]
                if (up is not None and up[j] == win) or \
                   (down is not None and down[j] == win) or \
                   (j > 0 and row[j - 1] == win) or \
                   (j + 1 < c and row[j + 1] == win):
                    if new_row[j] != win:
                        new_row[j] = win
                        changed = True

        grid = new_grid
        if not changed:
            break

    for i in range(r):
        print(grid[i].decode())

    if case != t - 1:
        print()