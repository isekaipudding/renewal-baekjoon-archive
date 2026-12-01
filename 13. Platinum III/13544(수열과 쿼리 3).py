# 링크 : https://acmicpc.net/problem/13544
import sys
from bisect import bisect_right

input = sys.stdin.readline

def query(left:int, right:int, k:int) -> int:
    # 0-based 반열린 구간 [left, right)에서 k보다 큰 원소 개수 조회
    left += N
    right += N
    result:int = 0

    while left < right:
        if left & 1:
            node:list = tree[left]
            result += len(node) - bisect_right(node, k)
            left += 1
        if right & 1:
            right -= 1
            node = tree[right]
            result += len(node) - bisect_right(node, k)
        left >>= 1
        right >>= 1

    return result

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
M:int = int(input().rstrip())

# 바텀-업 머지 소트 트리 빌드 (크기 2 * N)
tree:list = [[] for _ in range(2 * N)]
for i in range(N):
    tree[N + i] = [L[i]]
for i in range(N - 1, 0, -1):
    # Timsort가 이미 정렬된 두 리스트를 C-레벨에서 O(|A| + |B|)로 병합
    tree[i] = sorted(tree[i << 1] + tree[i << 1 | 1])

# 온라인 쿼리 처리 (직전 결과 LAST와 XOR 복호화)
LAST:int = 0
for _ in range(M):
    a, b, c = map(int, input().split())
    i:int = a ^ LAST
    j:int = b ^ LAST
    k:int = c ^ LAST
    # 1-based -> 0-based
    LAST = query(i - 1, j, k)
    print(LAST)