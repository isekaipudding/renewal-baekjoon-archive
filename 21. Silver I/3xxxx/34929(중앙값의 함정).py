# 링크: https://acmicpc.net/problem/34929
import sys

input = sys.stdin.readline

# 자료 구조 스택(stack)을 활용해야 하는 문제
N:int = int(input().rstrip())
stack:list = list(map(int, input().split()))

# 예외 처리
if N == 1:
    print(stack[0])
    sys.exit(0)
    
stack.sort(reverse=True)

L:list = []
while len(stack) > 1:
    a = stack.pop()
    b = stack.pop()
    c = stack.pop()
    L.append((a, b, c))
    stack.append(b)

print(stack[0])
for a, b, c in L:
    print(a, b, c)