# 링크: https://acmicpc.net/problem/1758
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = []

for _ in range(N):
    L.append(int(input().rstrip()))
    
L.sort(reverse=True)

result:int = 0
for i in range(N):
    if L[i] - i > 0:
        result += L[i] - i
        
print(result)