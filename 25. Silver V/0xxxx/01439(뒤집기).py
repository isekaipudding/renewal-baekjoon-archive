# 링크: https://acmicpc.net/problem/1439
import sys

input = sys.stdin.readline

S:str = input().rstrip()
count:int = 1
TEMP:str = S[0]
for i in range(len(S)):
    if TEMP != S[i]:
        TEMP = str(int(TEMP) ^ 1)
        count += 1
print(count // 2)