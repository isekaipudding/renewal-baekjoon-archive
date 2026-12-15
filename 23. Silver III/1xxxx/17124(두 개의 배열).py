# 링크: https://acmicpc.net/problem/17124
import sys

input = sys.stdin.readline

def binary_search(array, target):
    lo, hi = 0, len(array) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if array[mid] == target:
            return target
        if array[mid] > target:
            hi = mid - 1
            continue
        if array[mid] < target:
            lo = mid + 1
    # 예외 처리
    if hi == 0:
        return array[1]
    if hi == len(array) - 1:
        return array[-1]
    
    if array[lo] - target >= target - array[hi]:
        return array[hi]
    else:
        return array[lo]

T:int = int(input().rstrip())
for i in range(T): 
    N, M = map(int, input().split())
    A:list = list(map(int, input().split()))
    B:list = [0] + list(map(int, input().split()))
    B.sort()
    
    result:int = 0
    for n in A:
        TEMP:int = binary_search(B, n)
        result += TEMP
    print(result)