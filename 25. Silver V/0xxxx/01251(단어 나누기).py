# 링크: https://acmicpc.net/problem/1251
import sys

input = sys.stdin.readline

original:str = input().rstrip()
reversed_string:str = original[::-1]
length:int = len(original)
L:list = []

# 브루트 포스 알고리즘 사용. 모든 경우들을 리스트 안에 다 대입합니다.
for i in range(1, length-1, 1):
    for j in range(i+1, length, 1):
        first, second, third = reversed_string[0:i:1], reversed_string[i:j:1], reversed_string[j:length:1]
        L.append(third+second+first) # 오직 third+second+first만 추가합니다.
        
L.sort() # 사전 순으로 정렬합니다.
print(L[0])