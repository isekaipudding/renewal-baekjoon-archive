# 링크 : https://acmicpc.net/problem/14428
import sys

input = sys.stdin.readline

# N <= 100,000 < 2^17 이므로 하위 17비트에 1-based 인덱스, 상위 비트에 값을 패킹
SHIFT = 17
MASK = (1 << SHIFT) - 1
INF = 1 << 50

N:int = int(input().rstrip())
tree:list = [INF] * (2 * N)

def update(index:int, value:int) -> None:
    p:int = N + index - 1
    tree[p] = (value << SHIFT) | index
    p >>= 1
    while p:
        a:int = tree[p << 1]
        b:int = tree[p << 1 | 1]
        new_min:int = a if a < b else b
        if tree[p] == new_min:
            break
        tree[p] = new_min
        p >>= 1

def query(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 최솟값 인덱스(1-based) 반환
    left += N
    right += N
    best:int = INF

    while left < right:
        if left & 1:
            value:int = tree[left]
            if value < best:
                best = value
            left += 1
        if right & 1:
            right -= 1
            value = tree[right]
            if value < best:
                best = value
        left >>= 1
        right >>= 1

    return best & MASK

# 별도 배열 L 없이 리프 구간 [N, 2N)에 (값 << 17) | 인덱스 형태로 직접 입력
for index, value in enumerate(map(int, input().split()), 1):
    tree[N + index - 1] = (value << SHIFT) | index

# 바텀-업 초기 빌드: O(N)
for i in range(N - 1, 0, -1):
    a:int = tree[i << 1]
    b:int = tree[i << 1 | 1]
    tree[i] = a if a < b else b

# 쿼리 처리
M:int = int(input().rstrip())
for _ in range(M):
    cmd, a, b = map(int, input().split())
    if cmd == 1:
        update(a, b)
    if cmd == 2:
        # 1-based 닫힌 구간 [a, b] -> 0-based 반열린 구간 [a - 1, b)
        print(query(a - 1, b))