# 링크: https://acmicpc.net/problem/19599
import sys

input = sys.stdin.readline

def binary_search(left:int, right:int, depth:int) -> None:
    mid:int = (left + right) // 2
    B[mid] = depth

    if left <= mid - 1:
        binary_search(left, mid - 1, depth + 1)
    if mid + 1 <= right:
        binary_search(mid + 1, right, depth + 1)

def ternary_search(left:int, right:int, depth:int) -> None:
    third:int = (right - left) // 3
    lt:int = left + third
    rt:int = right - third

    T[lt] = depth
    next_depth:int = depth + 2

    if lt == rt:
        if left <= lt - 1:
            ternary_search(left, lt - 1, next_depth)
        if lt + 1 <= right:
            ternary_search(lt + 1, right, next_depth)
    else:
        T[rt] = depth + 1
        if left <= lt - 1:
            ternary_search(left, lt - 1, next_depth)
        if lt + 1 <= rt - 1:
            ternary_search(lt + 1, rt - 1, next_depth)
        if rt + 1 <= right:
            ternary_search(rt + 1, right, next_depth)

N:int = int(input().rstrip())
B:list = [0] * N
T:list = [0] * N

if N > 0:
    binary_search(0, N - 1, 0)
    ternary_search(0, N - 1, 0)

less:int = 0
equal:int = 0
greater:int = 0

for b, t in zip(B, T):
    if b < t:
        less += 1
    elif b == t:
        equal += 1
    else:
        greater += 1

print(f"{less}\n{equal}\n{greater}")