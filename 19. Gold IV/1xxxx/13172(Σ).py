# 링크: https://acmicpc.net/problem/13172
import sys

input = sys.stdin.readline

MOD = 1_000_000_007

M:int = int(input().rstrip())
result:int = 0
for _ in range(M):
    N, S = map(int, input().split())
    result = (result + (S * pow(N, MOD - 2, MOD)) % MOD) % MOD

print(result)