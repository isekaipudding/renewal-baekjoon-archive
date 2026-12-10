# 링크: https://acmicpc.net/problem/35152
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

x, y = 1, N

i = 1

while i * i <= N:
    if not N % i:
        x = i
        y = N // i
    i += 1

V = x + y + 2

print(V)
print("1 2")

for i in range(x):
    print(f"1 {3 + i}")

for i in range(y):
    print(f"2 {x + 3 + i}")