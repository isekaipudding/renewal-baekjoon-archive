# 링크 : https://acmicpc.net/problem/10999
import sys

input = sys.stdin.readline

def push(p:int) -> None:
    # 루트(1)부터 리프 p의 부모까지 지연 값을 아래로 전파
    for s in range(h, 0, -1):
        index:int = p >> s
        value:int = lazy[index]
        if value:
            half_len:int = 1 << (s - 1)
            left:int = index << 1
            right:int = left | 1
            delta:int = value * half_len
            tree[left] += delta
            tree[right] += delta
            if s > 1:
                lazy[left] += value
                lazy[right] += value
            lazy[index] = 0

def pull(p:int) -> None:
    # 리프 p의 부모부터 루트(1)까지 구간 합을 위로 갱신
    segment_len:int = 2
    p >>= 1
    while p:
        tree[p] = tree[p << 1] + tree[p << 1 | 1] + lazy[p] * segment_len
        p >>= 1
        segment_len <<= 1

def update_range(left:int, right:int, value:int) -> None:
    # 0-based 반열린 구간 [left, right)에 value 더하기
    left += size
    right += size
    l0:int = left
    r0:int = right
    segment_len:int = 1

    while left < right:
        if left & 1:
            tree[left] += value * segment_len
            if left < size:
                lazy[left] += value
            left += 1
        if right & 1:
            right -= 1
            tree[right] += value * segment_len
            if right < size:
                lazy[right] += value
        left >>= 1
        right >>= 1
        segment_len <<= 1

    pull(l0)
    pull(r0 - 1)

def query_sum(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 구간 합 조회
    left += size
    right += size
    push(left)
    push(right - 1)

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

# 입력 처리
N, M, K = map(int, input().split())

h:int = (N - 1).bit_length()
size:int = 1 << h

# 리프 노드는 지연 전파가 필요 없으므로 lazy는 내부 노드 크기(size)만 할당
tree:list = [0] * (2 * size)
lazy:list = [0] * size

# 1. 리프 노드 직접 채우기 (별도 원본 리스트 L 생략)
for i in range(N):
    tree[size + i] = int(input().rstrip())

# 2. 바텀-업 빌드
for i in range(size - 1, 0, -1):
    tree[i] = tree[i << 1] + tree[i << 1 | 1]

# 3. 쿼리 처리
for _ in range(M + K):
    query:list = list(map(int, input().split()))
    if query[0] == 1:
        # 1-based -> 0-based
        update_range(query[1] - 1, query[2], query[3])
    if query[0] == 2:
        print(query_sum(query[1] - 1, query[2]))