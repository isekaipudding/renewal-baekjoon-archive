# 링크: https://acmicpc.net/problem/6537
import sys

read = sys.stdin.read

tokens:list = read().split()

for s in tokens:
    if s == "00e0":
        break

    n:int = int(s[:2]) * (10 ** int(s[3]))
    m:int = 1 << (n.bit_length() - 1)
    l:int = n - m
    result:int = 2 * l + 1
    print(result)