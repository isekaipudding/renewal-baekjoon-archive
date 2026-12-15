# 링크: https://acmicpc.net/problem/9471
import sys

input = sys.stdin.readline

# 피사노 주기 기초 문제입니다.

def pisano_period(N):
    f0, f1 = 0, 1
    f2 = f0 + f1
    for i in range(N ** 2):
        f2 = (f0 + f1) % N
        f0, f1 = f1, f2
        if f0 == 0  and f1 == 1:
            return i + 1
        
T:int = int(input().rstrip())

for _ in range(T):
    N, M = map(int, input().split())
    print(N, pisano_period(M))