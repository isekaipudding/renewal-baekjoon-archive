# 링크: https://acmicpc.net/problem/1064
import sys
import math

input = sys.stdin.readline

def ccw(x1, y1, x2, y2, x3, y3):
    return (x2-x1)*(y3-y2) - (y2-y1)*(x3-x2)

x1, y1, x2, y2, x3, y3 = map(int, input().split())

if ccw(x1, y1, x2, y2, x3, y3) == 0:
    print(-1.0)
else:
    line12:int = (x1 - x2) ** 2 + (y1 - y2) ** 2
    line23:int = (x2 - x3) ** 2 + (y2 - y3) ** 2
    line31:int = (x3 - x1) ** 2 + (y3 - y1) ** 2
    L:list = [line12, line23, line31]
    L.sort(reverse=True)
    print(math.sqrt(4 * L[0]) - math.sqrt(4 * L[2]))