# 링크: https://acmicpc.net/problem/17520
import sys

input = sys.stdin.readline

MOD = 16769023

N:int = int(input().rstrip())

N = (N + 1) // 2

result:int = 1
for _ in range(N) :
    result = (2 * result) % MOD
    
print(result)