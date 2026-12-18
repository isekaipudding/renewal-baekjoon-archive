# 링크: https://acmicpc.net/problem/11004
import sys

input = sys.stdin.readline

N, K = map(int, input().split())
L:list = list(map(int, input().split()))
L.sort()

# 1 기반 인덱스를 0 기반 인덱스로 변환
print(L[K-1])