# 링크: https://acmicpc.net/problem/2448
import sys

input=sys.stdin.readline

def check_2_powers(n):
    k = 0
    while (3 * (2 ** k)) < n:
        k += 1
    return 3 * (2 ** k)

def change(base):
    stars_length = len(base)
    temp = []
    for i in base:
        temp.append(' ' * stars_length + i + ' ' * stars_length)
    for i in base:
        temp.append(i + ' ' + i)
    return temp


N = int(input().rstrip())

if N % 3 == 0 and (N // 3) & ((N // 3) - 1) == 0:
    base = ['  *  ', ' * * ', '*****']
    while len(base) != N:
        base = change(base)

    for stars in base:
        print(stars)
else:
    next_n = check_2_powers(N)
    base = ['  *  ', ' * * ', '*****']
    
    while len(base) != next_n:
        base = change(base)

    rows = next_n - N
    spaces = rows

    for i in range(next_n - rows):
        print(base[i][spaces:-spaces])