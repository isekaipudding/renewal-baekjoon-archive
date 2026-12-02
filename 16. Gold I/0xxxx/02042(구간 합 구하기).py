# 링크 : https://acmicpc.net/problem/2042
import sys

input = sys.stdin.readline

def update_sum(index:int, value:int) -> None:
    index += N
    tree[index] = value
    index >>= 1
    while index:
        tree[index] = tree[index << 1] + tree[index << 1 | 1]
        index >>= 1

def query_sum(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 구간 합
    left += N
    right += N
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

# 데이터 입력 (N: 수의 개수, M: 변경 횟수, K: 구간 합 횟수)
N, M, K = map(int, input().split())

# 덧셈은 교환·결합법칙이 성립하므로 패딩 없이 2 * N 크기로 충분
tree:list = [0] * (2 * N)

# 별도 배열 L 없이 리프 구간 [N, 2N)에 초기값 직접 입력
for i in range(N, 2 * N):
    tree[i] = int(input().rstrip())

# 바텀-업 초기 빌드: O(N)
for i in range(N - 1, 0, -1):
    tree[i] = tree[i << 1] + tree[i << 1 | 1]

# 쿼리 처리
for _ in range(M + K):
    cmd, b, c = map(int, input().split())
    if cmd == 1:
        # 1-based b -> 0-based
        update_sum(b - 1, c)
    if cmd == 2:
        # 1-based b -> 0-based
        print(query_sum(b - 1, c))