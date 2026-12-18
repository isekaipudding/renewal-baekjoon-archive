# 링크: https://acmicpc.net/problem/2545
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())

for _ in range(T):
    blank = input().rstrip()
    A, B, C, D = map(int, input().split())
    
    a, b, c = sorted((A, B, C))
    
    s:int = a + b + c - D
    if s <= 0:
        print(0)
        continue

    x = min(a, s // 3)
    s -= x
    y = min(b, s // 2)
    z = s - y

    print(x * y * z)