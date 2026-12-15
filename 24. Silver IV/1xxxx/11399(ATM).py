# 링크: https://acmicpc.net/problem/11399
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))
L.sort(reverse=True)

result:int = 0

for i in range(N):
    result += L[i] * (i+1)
    
print(result)