# 링크: https://acmicpc.net/problem/1629
import sys

input = sys.stdin.readline

A, B, C = map(int, input().split())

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