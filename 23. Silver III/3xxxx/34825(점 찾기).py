# 링크: https://acmicpc.net/problem/34825
import sys

input = sys.stdin.readline

x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

if (x1 + y1 + x2 + y2) & 1:
    print(-1)
else:
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    distance:int = dx + dy
    if dx < dy:
        if y2 > y1:
            print(x1, y1 + distance // 2)
        else:
            print(x1, y1 - distance // 2)
    else:
        if x2 > x1:
            print(x1 + distance // 2, y1)
        else:
            print(x1 - distance // 2, y1)