# 링크 : https://acmicpc.net/problem/11868
import sys

input = sys.stdin.readline

# 스프라그-그런디 정리 기초 문제입니다.

N:int = int(input().rstrip())
L:list = list(map(int, input().split()))

grundy:int = 0

for stone in L:
    grundy ^= stone

if grundy:
    print("koosaga")
else:
    print("cubelover")