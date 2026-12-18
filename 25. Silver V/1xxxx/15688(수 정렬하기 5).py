# 링크: https://acmicpc.net/problem/15688
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = []

for _ in range(N):
    L.append(int(input().rstrip()))
    
L.sort()

for item in L:
    print(item)