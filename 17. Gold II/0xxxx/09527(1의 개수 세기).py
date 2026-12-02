# 링크 : https://acmicpc.net/problem/9527
import sys

input = sys.stdin.readline

def count_ones(n:int) -> int:
    # [0, n) 범위(0부터 n - 1까지)의 이진수 1의 총 개수
    if n <= 1:
        return 0

    total:int = 0
    for k in range((n - 1).bit_length()):
        half:int = 1 << k
        total += (n >> (k + 1)) << k
        rem:int = n & ((half << 1) - 1)
        if rem > half:
            total += rem - half
    return total

A, B = map(int, input().split())
print(count_ones(B + 1) - count_ones(A))