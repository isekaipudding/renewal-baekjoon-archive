# 링크: https://acmicpc.net/problem/1015
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

array:list = []
for index, value in enumerate(L):
    array.append([index, value])
    
array.sort(key=lambda x:(x[1], x[0]))

for i in range(N):
    array[i][1] = i

array.sort(key=lambda x:x[0])

result:list = [item[1] for item in array]

print(*result)