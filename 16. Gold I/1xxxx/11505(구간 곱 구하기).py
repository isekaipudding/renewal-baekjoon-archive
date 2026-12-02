# 링크 : https://acmicpc.net/problem/11505
import sys

input = sys.stdin.readline

MOD = 1_000_000_007

def update_prod(index:int, value:int) -> None:
    index += N
    tree[index] = value % MOD
    index >>= 1
    while index:
        tree[index] = (tree[index << 1] * tree[index << 1 | 1]) % MOD
        index >>= 1

def query_prod(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 구간 곱
    left += N
    right += N
    result:int = 1

    while left < right:
        if left & 1:
            result = (result * tree[left]) % MOD
            left += 1
        if right & 1:
            right -= 1
            result = (result * tree[right]) % MOD
        left >>= 1
        right >>= 1

    return result

N, M, K = map(int, input().split())

# 곱셈은 교환·결합법칙이 성립하므로 패딩 없이 2 * N 크기로 충분 (항등원 1)
tree:list = [1] * (2 * N)

# 별도 배열 L 없이 리프 구간 [N, 2N)에 초기값 직접 입력
for i in range(N, 2 * N):
    tree[i] = int(input().rstrip()) % MOD

# 바텀-업 초기 빌드: O(N)
for i in range(N - 1, 0, -1):
    tree[i] = (tree[i << 1] * tree[i << 1 | 1]) % MOD

# 쿼리 처리
for _ in range(M + K):
    a, b, c = map(int, input().split())
    if a == 1:
        # 1-based b -> 0-based (b - 1)
        update_prod(b - 1, c)
    if a == 2:
        # 1-based 닫힌 구간 [b, c] -> 0-based 반열린 구간 [b - 1, c)
        print(query_prod(b - 1, c))