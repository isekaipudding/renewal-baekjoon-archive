# 링크: https://acmicpc.net/problem/12902
import sys
import math

input = sys.stdin.readline

n:int = int(input().rstrip())
L:list = list(map(int, input().split()))

GCD:int = 0
MAX:int = 0
for x in L:
    GCD = math.gcd(GCD, x)
    MAX = max(MAX, x)

final_size:int = MAX // GCD
moves:int = final_size - n

print("Alice" if moves & 1 else "Bob")