# 링크 : https://acmicpc.net/problem/2357
import sys

input = sys.stdin.readline

def query(left:int, right:int) -> tuple:
    # 0-based 반열린 구간 [left, right)의 (최솟값, 최댓값)을 한 번에 조회
    left += N
    right += N
    MIN:int = 1000000001
    MAX:int = 0

    while left < right:
        if left & 1:
            value:int = tree_min[left]
            if value < MIN:
                MIN = value
            value = tree_max[left]
            if value > MAX:
                MAX = value
            left += 1
        if right & 1:
            right -= 1
            value = tree_min[right]
            if value < MIN:
                MIN = value
            value = tree_max[right]
            if value > MAX:
                MAX = value
        left >>= 1
        right >>= 1

    return MIN, MAX

N, M = map(int, input().split())

# min, max는 교환·결합법칙이 성립하므로 패딩 없이 2 * N 크기로 충분
tree_min:list = [0] * (2 * N)
tree_max:list = [0] * (2 * N)

# 별도 배열 L 없이 리프 구간 [N, 2N)에 초기값 직접 입력
for i in range(N, 2 * N):
    value:int = int(input().rstrip())
    tree_min[i] = value
    tree_max[i] = value

# 바텀-업 초기 빌드: O(N)
for i in range(N - 1, 0, -1):
    left_child:int = i << 1
    right_child:int = left_child | 1

    a:int = tree_min[left_child]
    b:int = tree_min[right_child]
    tree_min[i] = a if a < b else b

    a = tree_max[left_child]
    b = tree_max[right_child]
    tree_max[i] = a if a > b else b

# 쿼리 처리
for _ in range(M):
    a, b = map(int, input().split())
    # 1-based 닫힌 구간 [a, b] -> 0-based 반열린 구간 [a - 1, b)
    MIN, MAX = query(a - 1, b)
    print(f"{MIN} {MAX}")