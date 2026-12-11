# 링크: https://acmicpc.net/problem/2559
import sys

input = sys.stdin.readline

N, K = map(int, input().split())
L:list = list(map(int, input().split()))

prefix:list = [0 for _ in range(N+1)]
for i in range(1, N+1, 1) :
    prefix[i] = prefix[i-1] + L[i-1]

# 슬라이딩 윈도우
start, end = 0, K
result:int = - 10 ** 7
while end < N+1:
    result = max(result, prefix[end] - prefix[start])
    start += 1; end += 1

print(result)