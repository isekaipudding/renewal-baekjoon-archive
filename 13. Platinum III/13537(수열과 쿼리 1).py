# 링크 : https://acmicpc.net/problem/13537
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

tree:list = [[] for _ in range(2 * N)]

for i in range(N):
    tree[N + i] = [L[i]]

for i in range(N - 1, 0, -1):
    tree[i] = sorted(tree[i << 1] + tree[i << 1 | 1])

for _ in range(M):
    i, j, k = map(int, input().split())
    # 1-based 닫힌 구간 [i, j] -> 0-based 반열린 구간 [i - 1, j)
    print(query(i - 1, j, k))