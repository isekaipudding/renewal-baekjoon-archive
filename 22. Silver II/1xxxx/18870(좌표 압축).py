# 링크: https://acmicpc.net/problem/18870
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

sorted_list = sorted(set(L))
D:dict = dict()

for index, value in enumerate(sorted_list) :
    D[value] = index
    
result:list = [D[v] for v in L]
print(*result)