# 링크 : https://acmicpc.net/problem/13925
import sys

input = sys.stdin.readline

MOD = 1_000_000_007

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
T:int = int(input().rstrip())

# N 이상인 최소 2의 거듭제곱 크기와 트리 높이(log) 계산
size:int = 1
log:int = 0
while size < N:
    size <<= 1
    log += 1

# 2중 리스트 대신 평탄한 1차원 배열로 분리 (lazy는 내부 노드 size개만 필요)
tree:list = [0] * (2 * size)
lazy_mul:list = [1] * size
lazy_add:list = [0] * size
seg_len:list = [0] * (2 * size)

# 바텀업 초기 빌드: O(N)
for i in range(N):
    tree[size + i] = L[i] % MOD
for i in range(size, 2 * size):
    seg_len[i] = 1
for i in range(size - 1, 0, -1):
    tree[i] = (tree[i << 1] + tree[i << 1 | 1]) % MOD
    seg_len[i] = seg_len[i << 1] << 1

def apply_node(node:int, mul:int, add:int) -> None:
    # node의 구간 합에 아핀 변환 (x -> mul * x + add) 즉시 반영
    tree[node] = (tree[node] * mul + add * seg_len[node]) % MOD
    # 리프 노드는 자식이 없으므로 내부 노드(node < size)에만 지연 태그 합성
    if node < size:
        lazy_mul[node] = (lazy_mul[node] * mul) % MOD
        lazy_add[node] = (lazy_add[node] * mul + add) % MOD

def push(node:int) -> None:
    mul:int = lazy_mul[node]
    add:int = lazy_add[node]
    # 항등 변환 (1, 0)이면 전파 생략
    if mul == 1 and add == 0:
        return
    apply_node(node << 1, mul, add)
    apply_node(node << 1 | 1, mul, add)
    lazy_mul[node] = 1
    lazy_add[node] = 0

def update_range(left:int, right:int, mul:int, add:int) -> None:
    # 0-based 반열린 구간 [left, right)에 아핀 변환 (mul, add) 적용
    left += size
    right += size

    # 1. 경계에 걸친 조상 노드의 지연 태그를 위에서 아래로 전파
    for i in range(log, 0, -1):
        if ((left >> i) << i) != left:
            push(left >> i)
        if ((right >> i) << i) != right:
            push((right - 1) >> i)

    # 2. 바텀업으로 구간을 덮는 노드에 아핀 변환 적용
    l:int = left
    r:int = right
    while l < r:
        if l & 1:
            apply_node(l, mul, add)
            l += 1
        if r & 1:
            r -= 1
            apply_node(r, mul, add)
        l >>= 1
        r >>= 1

    # 3. 경계에 걸친 조상 노드의 구간 합을 아래에서 위로 재계산
    for i in range(1, log + 1):
        if ((left >> i) << i) != left:
            p:int = left >> i
            tree[p] = (tree[p << 1] + tree[p << 1 | 1]) % MOD
        if ((right >> i) << i) != right:
            p = (right - 1) >> i
            tree[p] = (tree[p << 1] + tree[p << 1 | 1]) % MOD

def query_sum(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 구간 합 조회
    left += size
    right += size

    # 경계 조상의 지연 태그만 먼저 내림
    for i in range(log, 0, -1):
        if ((left >> i) << i) != left:
            push(left >> i)
        if ((right >> i) << i) != right:
            push((right - 1) >> i)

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

    return result % MOD

for _ in range(T):
    query:list = list(map(int, input().split()))
    cmd:int = query[0]
    # 1-based 닫힌 구간 [l, r] -> 0-based 반열린 구간 [l - 1, r)
    start_index:int = query[1] - 1
    end_index:int = query[2]

    if cmd == 1:
        # 구간 덧셈: x -> 1 * x + v
        update_range(start_index, end_index, 1, query[3] % MOD)
    elif cmd == 2:
        # 구간 곱셈: x -> v * x + 0
        update_range(start_index, end_index, query[3] % MOD, 0)
    elif cmd == 3:
        # 구간 대입: x -> 0 * x + v
        update_range(start_index, end_index, 0, query[3] % MOD)
    elif cmd == 4:
        print(query_sum(start_index, end_index))