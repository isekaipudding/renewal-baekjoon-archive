# 링크: https://acmicpc.net/problem/2143
import sys

input = sys.stdin.readline

def get_subarray_sums(n, array):
    sums:list = []
    for i in range(n):
        current:int = 0
        for j in range(i, n):
            current += array[j]
            sums.append(current)
    return sums

def lower_bound(array, target):
    lo, hi = 0, len(array)
    while lo < hi:
        mid:int = (lo + hi) // 2
        if array[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

def upper_bound(array, target):
    lo, hi = 0, len(array)
    while lo < hi:
        mid:int = (lo + hi) // 2
        if array[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo

def binary_search(array, target):
    return upper_bound(array, target) - lower_bound(array, target)

T:int = int(input().rstrip())
N:int = int(input().rstrip())
A:list = list(map(int, input().split()))
M:int = int(input().rstrip())
B:list = list(map(int, input().split()))

sum_A:list = get_subarray_sums(N, A)
sum_B:list = get_subarray_sums(M, B)

sum_B.sort()

result:int = 0

for a in sum_A:
    result += binary_search(sum_B, T - a)

print(result)