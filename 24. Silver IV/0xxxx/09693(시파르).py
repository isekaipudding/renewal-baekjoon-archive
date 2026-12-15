# 링크: https://acmicpc.net/problem/9693
import sys

input = sys.stdin.readline

# a * 10^n 형식으로 표현할 때 10^n = 2^n * 5^n입니다.
# a * 10^n = b * 2^m * 5^n일 때 항상 m >= n이므로 5^n만 구하면 됩니다.

index:int = 0
while True:
    index += 1
    N:int = int(input().rstrip())
    if N == 0:
        break
    
    result:int = 0
    TEMP:int = 5
    
    while TEMP <= N:
        result += N // TEMP
        TEMP *= 5
    
    print(f"Case #{index}: {result}")