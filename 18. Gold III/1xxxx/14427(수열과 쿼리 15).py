# 링크 : https://acmicpc.net/problem/14427
import sys

input = sys.stdin.readline

# N <= 100,000 < 2^17 이므로 하위 17비트에 1-based 인덱스, 상위 비트에 값을 패킹
SHIFT = 17
MASK = (1 << SHIFT) - 1

N:int = int(input().rstrip())
tree:list = [0] * (2 * N)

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
    cmd, *args = map(int, input().split())
    if cmd == 1:
        update(args[0], args[1])
    if cmd == 2:
        # 전체 구간의 최솟값은 항상 루트(tree[1])에 유지됨
        print(tree[1] & MASK)