# 링크: https://acmicpc.net/problem/32201
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L1:list = list(map(int, input().split()))
L2:list = list(map(int, input().split()))

D1:dict = dict()
for index, value in enumerate(L1):
    D1[value] = index
    
D2:dict = dict()
for index, value in enumerate(L2):
    D2[value] = index
    
max:int = 0
result:list = []

for item in L2:
    if D1[item] - D2[item] > max:
        result.clear()
        max = D1[item] - D2[item]
        result.append(item)
        continue
    if D1[item] - D2[item] == max:
        result.append(item)
    
print(*result)