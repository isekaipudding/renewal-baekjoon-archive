# 링크 : https://acmicpc.net/problem/18122
import sys

input = sys.stdin.readline

MOD = 1_000_000_007

N:int = int(input().rstrip())

result:int = (pow(2, N+2, MOD) - 5) % MOD

print(result)