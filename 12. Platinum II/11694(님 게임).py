# 링크 : https://acmicpc.net/problem/11694
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

dol:int = 0
status:bool = False

for i in range(N):
    dol ^= L[i]
    if dol > 1:
        status = True

result:str = ""

if status:
    if not dol:
        result = "cubelover"
    else:
        result = "koosaga"
else:
    if dol:
        result = "cubelover"
    else:
        result = "koosaga"

print(result)