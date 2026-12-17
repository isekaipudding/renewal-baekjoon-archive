# 링크: https://acmicpc.net/problem/26069
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
S:set = set()
S.add('ChongChong') # 문제에서 기록상 1회 이상 주어진다는 조건이 있으므로 추가

for i in range(N):
    TEMP:set = set(map(str, input().split()))
    if len(TEMP.intersection(S)):
        L:list = list(TEMP - S)
        if len(L) == 1: # 반례: ChongChong ChongChong으로 주어지면 L 길이가 0이 되어 IndexError 발생
            S.add(L[0])

print(len(S))