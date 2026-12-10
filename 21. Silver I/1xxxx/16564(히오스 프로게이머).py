# 링크: https://acmicpc.net/problem/16564
import sys

input = sys.stdin.readline

N, K = map(int, input().split())

stack:list = []

for _ in range(N):
    stack.append(int(input().rstrip()))
stack.sort(reverse=True)

TEMP:int = 1
while K>0 and len(stack) > 1:
    if (stack[-2]-stack[-1]) * TEMP <= K:
        K -= (stack[-2]-stack[-1]) * TEMP
        TEMP += 1
        stack.pop()
    else:
        break
stack[-1] += K//TEMP
print(stack[-1])