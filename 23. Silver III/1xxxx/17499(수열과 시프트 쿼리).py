# 링크: https://acmicpc.net/problem/17499
import sys

input = sys.stdin.readline

# deque 없이 수열과 시프트 쿼리 해결하기

N, Q = map(int, input().split())
L:list = list(map(int, input().split()))
index:int = 0

for _ in range(Q):
    query:list = list(map(int, input().split()))
    cmd:int = query[0]
    
    if cmd == 1:
        L[(query[1] - 1 + index) % N] += query[2]
    elif cmd == 2:
        index -= query[1]
    elif cmd == 3:
        index += query[1]
        
for i in range(N):
    if i > 0:
        print(" ", end='')
    print(L[(index + i) % N], end='')