# 링크: https://acmicpc.net/problem/17286
import sys
import math

input = sys.stdin.readline

x0, y0 = map(int, input().split())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
x3, y3 = map(int, input().split())

L01:int = (x1 - x0) ** 2 + (y1 - y0) ** 2
L02:int = (x2 - x0) ** 2 + (y2 - y0) ** 2
L03:int = (x3 - x0) ** 2 + (y3 - y0) ** 2

L12:int = (x2 - x1) ** 2 + (y2 - y1) ** 2
L23:int = (x3 - x2) ** 2 + (y3 - y2) ** 2
L31:int = (x1 - x3) ** 2 + (y1 - y3) ** 2

L:list[float] = [
    math.sqrt(L01) + math.sqrt(L12) + math.sqrt(L23),
    math.sqrt(L01) + math.sqrt(L31) + math.sqrt(L23),
    math.sqrt(L02) + math.sqrt(L23) + math.sqrt(L31),
    math.sqrt(L02) + math.sqrt(L12) + math.sqrt(L31),
    math.sqrt(L03) + math.sqrt(L31) + math.sqrt(L12),
    math.sqrt(L03) + math.sqrt(L23) + math.sqrt(L12)
]
L.sort()
print(int(L[0]))