# 링크: https://acmicpc.net/problem/1059
import sys

input = sys.stdin.readline

def binary_search(array, target):
    lo, hi = 0, len(array) - 1
    while lo <= hi :
        mid = (lo + hi) // 2
        if array[mid] == target:
            return None
        if array[mid] > target:
            hi = mid - 1
        else:
            lo = mid + 1
    # target보다 약간 작은 값의 index 반환
    return hi

def solve(A, T):
    index:int = binary_search(A, T)
    
    # 만약 집합 S 안에 n이 포함되어 있다면 좋은 구간이 없으므로 0 반환
    if index == None:
        return 0
    # 브루트 포스 대신 수학적인 기법을 사용하기 위해 좋은 구간이 있을 수 있는 최소 범위 및 최대 범위 지정
    lo, hi = A[index] + 1, A[index + 1] - 1
    # 만약 최소 범위가 최대 범위보다 작지 않으면 좋은 구간이 없으므로 0 반환
    if lo >= hi:
        return 0
    # 애드 혹(공식 유도)으로 시간 복잡도 O(1)으로 바로 해결!
    # 이러면 S의 원소가 최대 10^18라고 해도 바로 해결 가능!
    return (T - lo) * (hi - T + 1) + (hi - T)

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
A:list = [0] + L
A.sort()
T:int = int(input().rstrip())

print(solve(A, T))