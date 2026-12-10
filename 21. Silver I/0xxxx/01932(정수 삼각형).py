# 링크: https://acmicpc.net/problem/1932
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
dp:list = [int(input().rstrip())]

for _ in range(N - 1):
    numbers:list = list(map(int, input().split()))
    padded:list = [0] + dp + [0]
    dp = [numbers[j] + max(padded[j], padded[j + 1]) for j in range(len(numbers))]

print(max(dp))