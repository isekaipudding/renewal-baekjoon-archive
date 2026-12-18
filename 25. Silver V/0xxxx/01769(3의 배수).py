# 링크: https://acmicpc.net/problem/1769
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
count:int = 0

while N >= 10:
    TEMP:int = 0
    N_TEMP:str = str(N)
    for i in range(len(N_TEMP)):
        TEMP += int(N_TEMP[i])
    N = TEMP
    count += 1

print(count)
print("YES" if N % 3 == 0 else "NO")