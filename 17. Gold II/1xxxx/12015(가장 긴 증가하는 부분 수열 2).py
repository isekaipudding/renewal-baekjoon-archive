# 링크 : https://acmicpc.net/problem/12015
import sys

input = sys.stdin.readline

INF = 10 ** 9

def lower_bound(array, target):
    lo, hi = 0, len(array)
    while lo < hi:
        mid = (lo + hi) // 2
        if array[mid] < target:
            lo = mid + 1
        else: # array[mid] >= target
            hi = mid
    return lo # target을 넣을 위치

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

tails:list = []
for i in range(N):
    position:int = lower_bound(tails, L[i])
    if position == len(tails):
        tails.append(L[i])
    else:
        tails[position] = L[i]
        
print(len(tails))