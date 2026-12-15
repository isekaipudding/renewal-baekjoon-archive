# 링크: https://acmicpc.net/problem/34937
import sys

input = sys.stdin.readline

MOD = 1000000007

N, M = map(int, input().split())

print(pow(3, N * (M - 1) + M * (N - 1), MOD))