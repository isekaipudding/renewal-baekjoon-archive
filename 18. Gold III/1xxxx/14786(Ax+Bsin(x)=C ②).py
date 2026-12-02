# 링크 : https://acmicpc.net/problem/14786
import sys
from math import sin

input = sys.stdin.readline

A, B, C = map(int, input().split())

low:float = (C - B) / A
high:float = (C + B) / A

for _ in range(100):
    mid:float = (low + high) / 2.0
    if A * mid + B * sin(mid) < C:
        low = mid
    else:
        high = mid

print(f"{low:.19f}")