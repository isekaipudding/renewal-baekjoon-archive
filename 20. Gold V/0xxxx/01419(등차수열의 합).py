# 링크: https://acmicpc.net/problem/1419
import sys
import math

input = sys.stdin.readline

l:int = int(input().rstrip())
r:int = int(input().rstrip())
k:int = int(input().rstrip())

result:int = 0

if k == 2:
    if r >= 3:
        if l < 3:
            result = r - 2
        else:
            result = r - (l - 1)
    else:
        result = 0
if k == 3:
    if r >= 6:
        if l < 6:
            result = r // 3 - 1
        else:
            result = r // 3 - int(math.ceil(l / 3)) + 1
    else:
        result = 0
if k == 4:
    if 10 <= r < 14:
        if l <= 10:
            result = 1
        else:
            result = 0
    elif 14 <= r:
        if l <= 10:
            result = r // 2 - 5
        elif 10 < l < 14:
            result = r // 2 - 6
        else:
            result = r // 2 - int(math.ceil(l / 2)) + 1
    else:
        result = 0
if k == 5:
    if r >= 15:
        if l < 15:
            result = r // 5 - 2
        else:
            result = r // 5 - int(math.ceil(l / 5)) + 1
    else:
        result = 0

print(result)