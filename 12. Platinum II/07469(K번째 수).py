# 링크 : https://acmicpc.net/problem/7469
import sys
from bisect import bisect_right

input = sys.stdin.readline

def merge(A:list, B:list) -> list:
    # 두 정렬된 리스트를 O(|A| + |B|)로 병합
    merged:list = []
    i:int = 0
    j:int = 0
    la:int = len(A)
    lb:int = len(B)

    while i < la and j < lb:
        if A[i] <= B[j]:
            merged.append(A[i])
            i += 1
        else:
            merged.append(B[j])
            j += 1

    if i < la:
        merged.extend(A[i:])
    if j < lb:
        merged.extend(B[j:])
    return merged

def collect_nodes(left:int, right:int) -> list:
    # 0-based 반열린 구간 [left, right)을 구성하는 트리 노드들을 한 번만 수집
    left += n
    right += n
    nodes:list = []

    while left < right:
        if left & 1:
            nodes.append(tree[left])
            left += 1
        if right & 1:
            right -= 1
            nodes.append(tree[right])
        left >>= 1
        right >>= 1

    return nodes

n, m = map(int, input().split())
L:list = list(map(int, input().split()))

# 바텀-업 머지 소트 트리 빌드 (크기 2 * n)
tree:list = [[] for _ in range(2 * n)]
for i in range(n):
    tree[n + i] = [L[i]]
for i in range(n - 1, 0, -1):
    tree[i] = merge(tree[i << 1], tree[i << 1 | 1])

# 루트 노드 tree[1]이 이미 전체 원소의 정렬 리스트이므로 별도 정렬 생략
values:list = tree[1]

for _ in range(m):
    i, j, k = map(int, input().split())
    # 1-based -> 0-based
    nodes:list = collect_nodes(i - 1, j)

    # 수집된 노드들 위에서만 이진 탐색 수행
    lo, hi = 0, n - 1
    result:int = values[-1]
    while lo <= hi:
        mid:int = (lo + hi) >> 1
        x:int = values[mid]
        count:int = 0
        for node in nodes:
            count += bisect_right(node, x)
        if count >= k:
            result = x
            hi = mid - 1
        else:
            lo = mid + 1

    print(result)