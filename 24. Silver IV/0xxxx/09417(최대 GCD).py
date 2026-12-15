# 링크: https://acmicpc.net/problem/9417
import sys

input = sys.stdin.readline

# 아... 이것은 『유클리드 호제법』이라는 것이다.
def gcd(a, b) -> int:
    while b:
        a, b = b, a % b
    return a

N:int = int(input().rstrip())

for i in range(N):
    MAX:int = 1
    L:list = list(map(int, input().split()))
    for j in range(0, len(L), 1):
        for k in range(j+1, len(L), 1):
            A, B = L[j], L[k]
            MAX = max(MAX, gcd(A, B))
    print(MAX)