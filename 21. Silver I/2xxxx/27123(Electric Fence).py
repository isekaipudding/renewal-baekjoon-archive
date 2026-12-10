# 링크: https://acmicpc.net/problem/27123
import sys
import math

input = sys.stdin.readline
gcd = math.gcd

n, m, p = map(int, input().split())

double_area = p * m

b = p
b += gcd(n, m)
b += gcd(abs(n - p), m)

result = (double_area - b + 2) >> 1

print(result)