# 링크: https://acmicpc.net/problem/25192
import sys

input = sys.stdin.readline

T:int = int(input().rstrip())

S:set = set()
count:int = 0
for i in range(T):
    IN:str=input().rstrip()
    if IN == "ENTER":
        count += len(S)
        S.clear()
    else: 
        S.add(IN)
count += len(S)
print(count)