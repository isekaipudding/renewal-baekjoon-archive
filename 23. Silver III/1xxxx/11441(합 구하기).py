# 링크: https://acmicpc.net/problem/11441
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

prefix:list = [0 for _ in range(N+1)]
for i in range(N):
    prefix[i+1] = prefix[i] + L[i]
    
T:int = int(input().rstrip())
for _ in range(T):
    u, v = map(int, input().split())
    print(prefix[v] - prefix[u-1])