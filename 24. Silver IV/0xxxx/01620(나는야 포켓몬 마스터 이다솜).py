# 링크: https://acmicpc.net/problem/1620
import sys

input = sys.stdin.readline

N, M = map(int, input().split())

L:list = [""]
for _ in range(N):
    L.append(input().rstrip())
    
D:dict = dict()
for index, value in enumerate(L):
    D[value] = index
    
for _ in range(M):
    cmd:str = input().rstrip()
    try:
        print(L[int(cmd)])
    except:
        print(D[cmd])