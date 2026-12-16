# 링크: https://acmicpc.net/problem/13706
import sys

input = sys.stdin.readline

def sqrt(N):
    lo, hi = 1, N
    while lo <= hi:
        mid = (lo + hi) // 2
        if mid * mid == N:
            return mid
        elif mid * mid > N:
            hi = mid - 1
        else:
            lo = mid + 1
    
N:int = int(input().rstrip())
print(sqrt(N))