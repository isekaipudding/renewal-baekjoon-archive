# 링크: https://acmicpc.net/problem/1158
import sys

input = sys.stdin.readline

n, k = map(int, input().split())

array:list = list(range(1, n + 1, 1))
result:list = []
index:int = 0

for _ in range(n):
    index = (index + k - 1) % len(array)
    result.append(str(array.pop(index)))

print(f"<{', '.join(result)}>")