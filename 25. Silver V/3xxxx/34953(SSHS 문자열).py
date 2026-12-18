# 링크: https://acmicpc.net/problem/34953
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

result:int = "SSH" * ((N - 1) // 3) + "S" * (N % 3)

if N % 3 == 0:
    result += "SSS"

print(result)