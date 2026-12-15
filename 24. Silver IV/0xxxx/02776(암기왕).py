# 링크: https://acmicpc.net/problem/2776
import sys
from collections import Counter

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    L1:list = list(map(int, input().split()))
    D:dict = dict(Counter(L1))
    M:int = int(input().rstrip())
    L2:list = list(map(int, input().split()))
    for index in range(M):
        try:
            TEMP:int = D[L2[index]]
            print(1)
        except:
            print(0)