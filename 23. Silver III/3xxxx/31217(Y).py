# 링크: https://acmicpc.net/problem/31217
import sys

input = sys.stdin.readline

MOD = 10**9 + 7

n, m = map(int, input().split())
degree:list = [0] * (n + 1)

for _ in range(m):
    u, v = map(int, input().split())
    degree[u] += 1
    degree[v] += 1

total_y_shapes:int = 0

for d in degree[1:]:
    if d >= 3:
        combinations:int = d * (d - 1) * (d - 2) // 6
        total_y_shapes = (total_y_shapes + combinations) % MOD

print(total_y_shapes)