# 링크: https://acmicpc.net/problem/17219
import sys

input = sys.stdin.readline

linkMap:dict = dict()
N, M = map(int, input().split())

for i in range(N):
    KEY, VALUE = map(str, input().split())
    linkMap[KEY] = VALUE
    
for i in range(M):
    queryURL:str = input().rstrip()
    if queryURL in linkMap.keys():
        print(linkMap[queryURL])