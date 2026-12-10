# 링크: https://acmicpc.net/problem/22984
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
P:list = list(map(float, input().split()))

total_expectation:int = 0.0

for p in P:
    total_expectation += p

for i in range(N - 1):
    total_expectation += P[i] * (1.0 - P[i + 1]) + (1.0 - P[i]) * P[i + 1]

print(f"{total_expectation:.10f}")