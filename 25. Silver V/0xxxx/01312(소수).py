# 링크: https://acmicpc.net/problem/1312
import sys

input = sys.stdin.readline

A, B, C = map(int, input().split())

current:int = A % B
result:int = 0

for _ in range(C):
    current *= 10
    result = current // B
    current %= B
    
print(result)