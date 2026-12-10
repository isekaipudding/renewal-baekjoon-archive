# 링크: https://acmicpc.net/problem/27941
import sys

input = sys.stdin.readline

xor_sum:list = [0] * 11

for _ in range(2047):
    coords:list = list(map(int, input().split()))
    for j in range(11):
        xor_sum[j] ^= coords[j]

print(*xor_sum)