# 링크 : https://acmicpc.net/problem/28123
import sys

input = sys.stdin.readline

N, K, X = map(int, input().split())

result:int = N - 3 * K - (X >= 1) - (X >= 2) - (X >= 5) + 4
print(result)