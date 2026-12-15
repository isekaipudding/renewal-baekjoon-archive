# 링크: https://acmicpc.net/problem/21921
import sys

input = sys.stdin.readline

N, X = map(int, input().split())
L:list = list(map(int, input().split()))

prefix:list = [0 for _ in range(N+1)]
for i in range(1, N+1, 1):
    prefix[i] = prefix[i-1] + L[i-1]

# 예외 처리
if prefix[-1] == 0:
    print("SAD")
    sys.exit(0)

# 슬라이딩 윈도우
start, end = 0, X
max_visit:int = - 2 * 10 ** 9
count:int = 0
while end < N+1:
    segment:int = prefix[end] - prefix[start]
    if segment > max_visit:
        max_visit = segment
        count = 1
        start += 1; end += 1
        continue
    if segment == max_visit:
        count += 1
        start += 1; end += 1
        continue
    if segment < max_visit:
        start += 1; end += 1
        continue

print(max_visit)
print(count)