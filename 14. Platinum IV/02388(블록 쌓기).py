# 링크 : https://acmicpc.net/problem/2388
import sys
from bisect import bisect_right
from itertools import accumulate, islice

# 입력이 최대 20만 줄이므로 buffer.read() + islice로 일괄 파싱
read = sys.stdin.buffer.read
token_iter = map(int, read().split())

N:int = next(token_iter)
M:int = next(token_iter)

front:list = list(islice(token_iter, N))
side:list = list(islice(token_iter, M))

# 불가능한 경우 처리 (정면과 측면의 최대 높이가 다르면 복원 불가)
if max(front) != max(side):
    print(-1)
    sys.exit(0)

# 오름차순 정렬 1회로 최소/최대 블록 계산에 모두 재사용
front.sort()
side.sort()

# 1. 최소 블록 개수 (두 정렬 배열의 투 포인터 병합)
min_blocks:int = 0
p1:int = 0
p2:int = 0
while p1 < N and p2 < M:
    if front[p1] == side[p2]:
        min_blocks += front[p1]
        p1 += 1
        p2 += 1
    elif front[p1] < side[p2]:
        min_blocks += front[p1]
        p1 += 1
    else:
        min_blocks += side[p2]
        p2 += 1

if p1 < N:
    min_blocks += sum(front[p1:])
if p2 < M:
    min_blocks += sum(side[p2:])

# 2. 최대 블록 개수 (누적합 + upper_bound)
pref:list = list(accumulate(side, initial=0))

max_blocks:int = 0
for h in front:
    count:int = bisect_right(side, h)
    max_blocks += pref[count] + h * (M - count)

print(min_blocks, max_blocks)