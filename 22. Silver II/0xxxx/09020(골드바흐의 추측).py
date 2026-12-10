# 링크: https://acmicpc.net/problem/9020
import sys

input = sys.stdin.readline

MAX_N = 10000
is_prime:list = [False, False] + [True] * (MAX_N - 1)

for p in range(2, int(MAX_N ** 0.5) + 1):
    if is_prime[p]:
        is_prime[p * p : MAX_N + 1 : p] = [False] * len(range(p * p, MAX_N + 1, p))

T:int = int(input().rstrip())

for _ in range(T):
    N:int = int(input().rstrip())
    for a in range(N // 2, 1, -1):
        if is_prime[a] and is_prime[N - a]:
            print(f"{a} {N - a}")
            break