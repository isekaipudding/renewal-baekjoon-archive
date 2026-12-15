# 링크: https://acmicpc.net/problem/13171
import sys

input = sys.stdin.readline

A:int = int(input().rstrip())
B:int = int(input().rstrip())
C:int = 1_000_000_007

TEMP:int = B
binary_code:str = bin(TEMP)[2::]

remainder:int = 1
for i in range(len(binary_code)) :
    if binary_code[i]  ==  "0": # A^2k = (A^k)^2
        remainder = (remainder * remainder) % C
    if binary_code[i]  ==  "1": # A^(2k+1) = (A^k)^2 * A
        remainder = (remainder * remainder) % C
        remainder = (remainder * (A % C)) % C

print(remainder)