# 링크 : https://acmicpc.net/problem/14565
import sys

input = sys.stdin.readline

# 확장 유클리드 호제법 기초 문제입니다.

def ext_gcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = ext_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return (g, x, y)

N, A = map(int, input().split())

plus_inv:int = N - A
g, x, y = ext_gcd(A, N)
product_inv:int = -1
if g == 1:
    product_inv = x % N
print(plus_inv, product_inv)