# 링크: https://acmicpc.net/problem/9663
import sys

input = sys.stdin.readline

def backtracking(row, cols, d1, d2):
    if row == n:
        return 1
    
    count = 0
    for col in range(n):
        if cols[col] or d1[row - col + n - 1] or d2[row + col]:
            continue

        cols[col] = d1[row - col + n - 1] = d2[row + col] = 1
        count += backtracking(row + 1, cols, d1, d2)

        cols[col] = d1[row - col + n - 1] = d2[row + col] = 0 

    return count

n = int(input().rstrip())

cols = [0 for _ in range(n)]

d1 = [0 for _ in range(2 * (n - 1) + 1)]
d2 = [0 for _ in range(2 * n)]

print(backtracking(0, cols, d1, d2))