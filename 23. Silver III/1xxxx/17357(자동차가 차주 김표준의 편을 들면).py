# 링크: https://acmicpc.net/problem/17357
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
A:list = [0] + list(map(int, input().split()))

prefix1:list = [0] * (N + 1)
prefix2:list = [0] * (N + 1)

for i in range(1, N + 1):
    value:int = A[i]
    prefix1[i] = prefix1[i - 1] + value
    prefix2[i] = prefix2[i - 1] + value * value

for k in range(1, N + 1):
    max_value:int = -1
    best_index:int = 1

    for i in range(1, N - k + 2):
        s1:int = prefix1[i + k - 1] - prefix1[i - 1]
        s2:int = prefix2[i + k - 1] - prefix2[i - 1]
        current_value:int = k * s2 - s1 * s1

        if current_value > max_value:
            max_value = current_value
            best_index = i

    print(best_index)
