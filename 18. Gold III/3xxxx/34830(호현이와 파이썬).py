# 링크: https://acmicpc.net/problem/34830
import sys

input = sys.stdin.readline

N:int = int(input().strip())

if N & 1:
    print(N * (N - 1) // 2)
else:
    print(N * N // 2 - 1)