# 링크: https://acmicpc.net/problem/20116
import sys

input = sys.stdin.readline

n, L = map(int, input().split())
x:list = list(map(int, input().split()))

suffix_sum:int = 0
is_stable:bool = True

for i in range(n - 1, 0, -1):
    suffix_sum += x[i]

    count:int = n - i
    left_boundary:int = count * (x[i - 1] - L)
    right_boundary:int = count * (x[i - 1] + L)

    if suffix_sum <= left_boundary or suffix_sum >= right_boundary:
        is_stable = False
        break

print("stable" if is_stable else "unstable")