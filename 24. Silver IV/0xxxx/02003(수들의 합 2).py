# 링크: https://acmicpc.net/problem/2003
import sys

input = sys.stdin.readline

N, M = map(int, input().split())
L:list = list(map(int, input().split()))

prefix:list = [0 for _ in range(N+1)]
for i in range(1, N+1, 1) :
    prefix[i] = prefix[i-1] + L[i-1]

# 슬라이딩 윈도우
start, end = 0, 1
result:int = 0
# prefix의 크기는 N+1이므로 end < N이 아닌 end < N+1로 변경할 것
while end < N+1:
    segment:int = prefix[end] - prefix[start]
    if segment < M:
        end += 1
        continue
    if segment == M:
        result += 1
        end += 1
        continue
    if segment > M:
        start += 1
        continue

print(result)