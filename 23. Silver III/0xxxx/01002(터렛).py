# 링크: https://acmicpc.net/problem/1002
import sys

input = sys.stdin.readline

def solve(x1, y1, r1, x2, y2, r2):
    if x1 == x2 and y1 == y2:
        if r1 == r2:
            return -1
        return 0
    if (x1 - x2) ** 2 + (y1 - y2) ** 2 in ((r1 - r2)**2, (r1 + r2)**2):
        return 1
    if (r1 - r2)**2 < (x1 - x2) ** 2 + (y1 - y2) ** 2 < (r1 + r2)**2:
        return 2
    return 0

T:int = int(input().rstrip())
for _ in range(T):
    x1, y1, r1, x2, y2, r2 = map(int, input().split())
    print(solve(x1, y1, r1, x2, y2, r2))