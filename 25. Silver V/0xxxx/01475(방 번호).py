# 링크: https://acmicpc.net/problem/1475
import sys

input = sys.stdin.readline

number:str = input().rstrip()
size:list[int] = [number.count(str(i)) for i in range(9)]
size[6] = (size[6] + number.count('9') + 1) // 2

print(max(size))