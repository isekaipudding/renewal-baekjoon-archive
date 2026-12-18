# 링크: https://acmicpc.net/problem/4383
import sys

input = sys.stdin.readline

while True:
    try:
        L:list = list(map(int, input().split()))
        visited:list = [False for _ in range(L[0])]
        visited[0] = True
        
        if L[0] == 1:
            print("Jolly")
        elif L[0] > 1:
            for i in range(2, len(L), 1):
                TEMP:int = abs(L[i] - L[i-1])
                if 1 <= TEMP and TEMP < L[0]:
                    visited[TEMP] = True
            status:bool = True
            for i in range(len(visited)):
                if visited[i] == False:
                    status = False
            if status == True:
                print("Jolly")
            else:
                print("Not jolly")
    except:
        break