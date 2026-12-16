# 링크: https://acmicpc.net/problem/18110
import sys

input=sys.stdin.readline

#반올림해주는 함수입니다.
def roundUp(num):
    if(num - int(num)) >= 0.5:
        return int(num) + 1
    else:
        return int(num)


N = int(input().rstrip())

if N == 0:
    print(0)
else:
    L:list = []
    
    for i in range(N):
        L.append(int(sys.stdin.readline().rstrip()))
        
    L.sort()
    roundUP_Number = roundUp(N * 0.15)
    
    print(roundUp(sum(L[roundUP_Number:N-roundUP_Number])/len(L[roundUP_Number:N-roundUP_Number])))