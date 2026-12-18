# 링크: https://acmicpc.net/problem/30987
import sys

input = sys.stdin.readline

def f(a, b, c, d, e, x):
    return a * x ** 3 // 3 + (b - d) * x ** 2 // 2 + (c - e) * x

x1, x2 = map(int, input().split())
a, b, c, d, e = map(int, input().split())

print(f(a, b, c, d, e, x2) - f(a, b, c, d, e, x1))