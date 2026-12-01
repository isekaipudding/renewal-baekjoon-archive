# 링크 : https://acmicpc.net/problem/13547
import math
import sys
from itertools import islice
from operator import countOf

# 입출력이 너무 많아서 read, write로 따로 설정합니다.
read = sys.stdin.buffer.read
write = sys.stdout.buffer.write

# Python 오버헤드 피하기 위해 C-level에 동작하도록 필요한 도구들 목록
# operator.countOf(it, val) -> https://docs.python.org/ko/3/library/operator.html
# map(k.__gt__, arr) — __gt__, __le__ -> https://docs.python.org/ko/3/reference/datamodel.html#basic-customization

token_iter = map(int, read().split())

N:int = next(token_iter)
L:list = list(islice(token_iter, N))
T:int = next(token_iter)

# 1. 각 원소의 직전/다음 등장 위치 전처리: O(N)
last:list = [-1] * (max(L) + 1)
prev_position:list = [-1] * N
next_position:list = [N] * N
for i, value in enumerate(L):
    p:int = last[value]
    if p != -1:
        prev_position[i] = p
        next_position[p] = i
    last[value] = i

# 2. 지그재그 모스 최적 블록 크기 B ≈ N * sqrt(2 / T)
block_size:int = max(1, int(N / math.sqrt(T / 2)))
blocks:list = [[] for _ in range(N // block_size + 1)]

# 1-based -> 0-based
for i in range(T):
    l:int = next(token_iter) - 1
    r:int = next(token_iter)
    blocks[l // block_size].append((r, l, i))

# 3. C-레벨 모스 스위핑 (항상 확장 먼저 수행해 current_left <= current_right 유지)
result:list = [0] * T
current_left:int = 0
current_right:int = 0
temp:int = 0

for block_index, value in enumerate(blocks):
    if not value:
        continue
    # 짝수 블록은 r 오름차순, 홀수 블록은 r 내림차순 (지그재그 정렬)
    value.sort(reverse=(block_index & 1) == 1)

    for right, left, query_index in value:
        if current_right < right:
            temp += countOf(map(current_left.__gt__, prev_position[current_right:right]), True)
            current_right = right
        if current_left > left:
            temp += countOf(map(current_right.__le__, next_position[left:current_left]), True)
            current_left = left
        if current_right > right:
            temp -= countOf(map(current_left.__gt__, prev_position[right:current_right]), True)
            current_right = right
        if current_left < left:
            temp -= countOf(map(current_right.__le__, next_position[current_left:left]), True)
            current_left = left

        result[query_index] = temp

# sys.stdout.buffer.write는 bytes만 허용하므로 .encode() 필수
write(("\n".join(map(str, result)) + "\n").encode())