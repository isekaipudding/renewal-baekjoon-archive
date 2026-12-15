# 링크: https://acmicpc.net/problem/18917
import sys

input = sys.stdin.readline

# 세상에 맙소사 이렇게 쉬운 "수열과 쿼리" 문제가 있다니!
# 이 멋진 수열에 쿼리를!

T:int=int(input().rstrip())
sum:int = 0
xor:int = 0

for i in range(T):
    IN:list=list(map(int,input().split()))
    
    if len(IN) == 2:
        if IN[0] == 1:
            sum += IN[1]
        if IN[0] == 2: 
            sum -= IN[1]
        xor ^= IN[1]
        
    if len(IN) == 1:
        if IN[0] == 3:
            print(sum)
        if IN[0] == 4:
            print(xor)