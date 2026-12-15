# 링크: https://acmicpc.net/problem/2417
import sys

input = sys.stdin.readline

# 원래라면 int(math.ceil(math.sqrt(N)))으로 한 방에 구할 수 있으나
# 여기서는 이진 탐색을 활용하여 math 없이 해결합니다.

def sqrt(N):
    if N == 0 or N == 1:
        return N
    lo, hi = 1, N
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid == N:
            return mid
        elif mid * mid > N:
            hi = mid - 1
        else:
            lo = mid + 1
    return lo

N:int = int(input().rstrip())
print(sqrt(N))