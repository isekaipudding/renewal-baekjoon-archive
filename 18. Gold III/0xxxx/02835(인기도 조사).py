# 링크: https://acmicpc.net/problem/2835
import sys

read = sys.stdin.buffer.read
write = sys.stdout.write

MAX_TIME = 86400
H = 17
size:int = 1 << H  # 131072 >= 86400 (각 노드 길이를 2의 거듭제곱으로 통일)

tree:list = [0] * (2 * size)
lazy:list = [0] * size

def time_to_sec(s:bytes) -> int:
    return (
        (s[0] - 48) * 36000
        + (s[1] - 48) * 3600
        + (s[3] - 48) * 600
        + (s[4] - 48) * 60
        + (s[6] - 48) * 10
        + (s[7] - 48)
    )

def push(p:int) -> None:
    # 루트(1)에서 p의 부모까지 내려오며 지연 태그 전파
    for s in range(H, 0, -1):
        node:int = p >> s
        d:int = lazy[node]
        if d:
            child_k:int = 1 << (s - 1)
            left_c:int = node << 1
            right_c:int = left_c | 1
            tree[left_c] += d * child_k
            tree[right_c] += d * child_k
            if s > 1:
                lazy[left_c] += d
                lazy[right_c] += d
            lazy[node] = 0

def pull(p:int) -> None:
    # 리프 p의 부모에서 루트까지 올라가며 구간 합 재계산
    k:int = 2
    p >>= 1
    while p:
        tree[p] = tree[p << 1] + tree[p << 1 | 1] + lazy[p] * k
        p >>= 1
        k <<= 1

def update_range(left:int, right:int, diff:int) -> None:
    # 0-based 반열린 구간 [left, right)에 diff 더하기
    left += size
    right += size
    l0:int = left
    r0:int = right - 1
    k:int = 1

    while left < right:
        if left & 1:
            tree[left] += diff * k
            if left < size:
                lazy[left] += diff
            left += 1
        if right & 1:
            right -= 1
            tree[right] += diff * k
            if right < size:
                lazy[right] += diff
        left >>= 1
        right >>= 1
        k <<= 1

    pull(l0)
    if r0 != l0:
        pull(r0)

def query_range(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 구간 합
    left += size
    right += size
    l0:int = left
    r0:int = right - 1

    push(l0)
    if r0 != l0:
        push(r0)

    result:int = 0
    while left < right:
        if left & 1:
            result += tree[left]
            left += 1
        if right & 1:
            right -= 1
            result += tree[right]
        left >>= 1
        right >>= 1
    return result

tokens:list = read().split()
pointer:int = 0

N:int = int(tokens[pointer])
pointer += 1
for _ in range(N):
    start_time:int = time_to_sec(tokens[pointer])
    end_time:int = time_to_sec(tokens[pointer + 2])
    pointer += 3

    if start_time <= end_time:
        update_range(start_time, end_time + 1, 1)
    else:
        update_range(start_time, MAX_TIME, 1)
        update_range(0, end_time + 1, 1)

Q:int = int(tokens[pointer])
pointer += 1

for _ in range(Q):
    start_time = time_to_sec(tokens[pointer])
    end_time = time_to_sec(tokens[pointer + 2])
    pointer += 3

    if start_time <= end_time:
        total_pop:int = query_range(start_time, end_time + 1)
        length:int = end_time - start_time + 1
    else:
        total_pop = query_range(start_time, MAX_TIME) + query_range(0, end_time + 1)
        length = (MAX_TIME - start_time) + (end_time + 1)

    write(f"{total_pop / length:.10f}" + "\n")