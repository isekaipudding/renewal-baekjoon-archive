# 링크: https://acmicpc.net/problem/30805
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
A:list = list(map(int, input().split()))
M:int = int(input().rstrip())
B:list = list(map(int, input().split()))

result:list = []
while True:
    sort_A:list = sorted(A, reverse=True) 

    MAX = -1
    
    for i in sort_A:
        if i in B:
            MAX = i 
            break

    if MAX == -1:
        break

    result.append(MAX)
    
    a_index = A.index(MAX) 
    b_index = B.index(MAX)
        
    A = A[a_index+1::1]
    B = B[b_index+1::1]

if len(result):
    print(len(result))
    print(*result)
else:
    print(0)