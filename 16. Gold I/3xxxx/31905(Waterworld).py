# 링크 : https://acmicpc.net/problem/31905
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
total:int = 0

for _ in range(n):
    row:list = list(map(int, input().split()))
    total += sum(row)

result:float = total / (n * m)
print(f"{result:.9f}")