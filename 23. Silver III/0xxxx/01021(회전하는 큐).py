# 링크: https://acmicpc.net/problem/1021
import sys
from collections import deque

input = sys.stdin.readline

# 기본적으로 O(log N)의 이진 탐색을 실시합니다.
# 만약 못 찾으면 O(N)의 순차적인 탐색을 실시합니다.
def binary_search(target):
    lo, hi = 0, len(queue) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if queue[mid] == target:
            return mid
        elif queue[mid] > target:
            hi = mid - 1
        else:
            lo = mid + 1
    # 만약 안 보인다면 브루트 포스 탐색 실시
    for i in range(N):
        if queue[i] == target:
            return i

N, M = map(int, input().split())
L:list = list(map(int, input().split()))
queue = deque([i for i in range(1, N+1, 1)])

result:int = 0

for i in range(M):
    target:int = L[i]
    index:int = binary_search(target)
    if N - index <= index:
        result += N - index
        queue.rotate(N - index)
    else:
        result += index
        queue.rotate(-index)
    queue.popleft()

    N -= 1
    
print(result)