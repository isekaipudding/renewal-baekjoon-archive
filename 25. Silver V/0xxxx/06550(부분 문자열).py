# 링크: https://acmicpc.net/problem/6550
import sys

input = sys.stdin.readline

while True:
    try:
        S, T = map(str, input().split())

        index:int = 0

        # 그리디 알고리즘 사용
        for i in range(len(T)):
            if index >= len(S):
                break
            if S[index] == T[i]:
                index += 1
                
        if index >= len(S):
            print("Yes")
        else:
            print("No")
    except:
        break