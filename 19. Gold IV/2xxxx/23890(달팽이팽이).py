# 링크: https://acmicpc.net/problem/23890
import sys
import math

input = sys.stdin.readline

radius:int = int(input().rstrip())

x:int = math.isqrt(2 * radius - 1)
y:int = radius - 1

if x * x + y * y == radius * radius:
    x -= 1
    
print(x, y)