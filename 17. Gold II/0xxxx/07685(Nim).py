# 링크 : https://acmicpc.net/problem/7685
import sys

input = sys.stdin.readline

# 스프라그-그런디 정리 기초 문제입니다.

while True:
    N:int = int(input().rstrip())
    if N == 0:
        break
    
    L:list = list(map(int, input().split()))
    
    grundy:int = 0
    
    for doll in L:
        grundy ^= doll
        
    if grundy:
        result:int = 0
        for doll in L:
            if grundy ^ doll < doll:
                result += 1
        print(result)
    else:
        print(0)