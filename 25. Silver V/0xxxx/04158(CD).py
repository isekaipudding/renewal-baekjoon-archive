# 링크: https://acmicpc.net/problem/4158
import sys

input = sys.stdin.readline

def binary_search(array, target):
    lo, hi = 0, len(array) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if array[mid] == target:
            return True
        elif array[mid] > target:
            hi = mid - 1
        else:
            lo = mid + 1
    return False

while True:
    N, M = map(int, input().split())
    if N == 0 and M == 0:
        break
    L1, L2 = [], []
    
    for _ in range(N):
        L1.append(int(input().rstrip()))
    for _ in range(M):
        L2.append(int(input().rstrip()))
    
    result:int = 0
    if N < M:
        for i in range(N):
            if binary_search(L2, L1[i]):
                result += 1
    else:
        for i in range(M):
            if binary_search(L1, L2[i]):
                result += 1
    
    print(result) 