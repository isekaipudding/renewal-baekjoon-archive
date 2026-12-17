# 링크: https://acmicpc.net/problem/1436
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

prefix:int = 0
count:int = 0

while True:
    if '666' in str(prefix):
        block_size:int = 1000
        start_suffix:int = 0
    elif prefix % 100 == 66:
        block_size = 100
        start_suffix = 600
    elif prefix % 10 == 6:
        block_size = 10
        start_suffix = 660
    else:
        block_size = 1
        start_suffix = 666

    if count + block_size >= N:
        suffix:int = start_suffix + (N - count - 1)
        print(prefix * 1000 + suffix)
        break

    count += block_size
    prefix += 1