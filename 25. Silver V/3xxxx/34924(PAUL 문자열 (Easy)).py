# 링크: https://acmicpc.net/problem/34924
import sys

input = sys.stdin.readline

def solve():
    try:
        N:int = int(input().rstrip())
        PAUL:str = input().rstrip()

        first, PAUL = PAUL.split("P")

        if len(first) & 1:
            print("NO")
            return

        second, PAUL = PAUL.split("A")

        if len(second) & 1:
            print("NO")
            return

        third, PAUL = PAUL.split("U")

        if len(third) & 1:
            print("NO")
            return
            
        fourth, PAUL = PAUL.split("L")

        if len(fourth) & 1:
            print("NO")
            return
        
        if len(PAUL) & 1:
            print("NO")
            return
            
        print("YES")
    except:
        print("NO")
        return
    
solve()