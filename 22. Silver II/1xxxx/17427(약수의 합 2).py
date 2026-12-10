# 링크: https://acmicpc.net/problem/17427
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

result:int = 0

for i in range(1, N + 1, 1):
    result += i * (N // i)

print(result)